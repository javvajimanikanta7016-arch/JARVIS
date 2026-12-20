import logging
from threading import RLock

from brain.llm import LLMClient
from audio.listener import Listener
from audio.speaker import Speaker
from automation.parser import CommandParser
from automation.router import Router
from memory.memory_manager import MemoryManager
from memory.memory_parser import MemoryParser
from notes.note_manager import NoteManager
from brain.context_manager import ContextManager
from brain.conversation_summarizer import ConversationSummarizer
from brain.learning_planner import LearningPlanner
from brain.goal_planner import GoalPlanner
from brain.task_executor import TaskExecutor
from brain.capability_selector import CapabilitySelector
from brain.reasoning_engine import ReasoningEngine
from brain.workflow_selector import WorkflowSelector
from brain.thought_engine import ThoughtEngine
from brain.user_model.user_model_manager import UserModelManager
from brain.user_model.behavior_tracker import BehaviorTracker
from brain.user_model.preference_learner import PreferenceLearner
from brain.ambiguity_detector import AmbiguityDetector
from brain.pending_request_manager import PendingRequestManager
from brain.conversation_state_manager import ConversationStateManager
from brain.session_manager import SessionManager
from brain.conversation_engine import ConversationEngine
from brain.conversation_orchestrator import ConversationOrchestrator
from brain.knowledge.knowledge_graph import KnowledgeGraph
from brain.learning.learning_manager import LearningManager
from brain.learning.lesson_generator import LessonGenerator
from brain.learning.quiz_generator import QuizGenerator
from brain.learning.answer_evaluator import AnswerEvaluator
from brain.user_model.profile_updater import ProfileUpdater
from brain.jarvis_core import JarvisCore
from utils.turn_speaker import TurnSpeaker

class Jarvis:

    def __init__(self, speaker = None):
        self.listener = Listener()
        self.speaker = TurnSpeaker(speaker or Speaker())
        # Conversation state and the speaker buffer are shared across turns.
        self._turn_lock = RLock()
        self.brain = LLMClient("qwen3:4b")
        self.summarizer = ConversationSummarizer(
           self.brain
        )
        self.context = ContextManager()
        self.state = ConversationStateManager()
        self.session = SessionManager()
        self.learning_planner = LearningPlanner()
        self.knowledge_graph = KnowledgeGraph()
        self.lesson_generator = LessonGenerator(
            self.brain
        )
        self.quiz_generator = QuizGenerator()
        self.answer_evaluator = AnswerEvaluator()
        self.learning_manager = LearningManager(
            self.learning_planner,
            self.knowledge_graph,
            self.session,
            self.lesson_generator,
            self.quiz_generator,
            self.answer_evaluator,
            self.brain
        )
        self.goal_planner = GoalPlanner(
            self.learning_manager
        )
        self.user_model = UserModelManager()
        self.behavior_tracker = BehaviorTracker()
        self.preference_learner = PreferenceLearner()
        self.profile_updater = ProfileUpdater(
            self.behavior_tracker,
            self.user_model,
            self.preference_learner
        )
        self.capability_selector = CapabilitySelector(
            self.learning_manager
        )
        self.reasoning_engine = ReasoningEngine()
        self.workflow_selector = WorkflowSelector()
        self.thought_engine = ThoughtEngine()
        self.ambiguity_detector = AmbiguityDetector()
        self.pending_request = PendingRequestManager()
        self.memory = MemoryManager()
        self.notes = NoteManager()
        self.parser = CommandParser()
        self.memory_parser = MemoryParser()
        self.conversation_engine = ConversationEngine(
            self.brain,
            self.context,
            self.memory,
            self.learning_manager,
            self.user_model
        )

        self.orchestrator = ConversationOrchestrator(
            self.conversation_engine,
            self.ambiguity_detector,
            self.pending_request,
            self.state,
            self.session,
            self.learning_planner,
            self.memory,
            self.summarizer,
            self.speaker
        )

        self.router = Router(
            self.speaker,
            self.brain,
            self.context,
            self.state,
            self.session,
            self.ambiguity_detector,
            self.memory,
            self.summarizer,
            self.learning_manager,
            self.orchestrator
        )
        
        self.executor = TaskExecutor(self.router)

        self.core = JarvisCore(
            parser=self.parser,
            capability_selector=self.capability_selector,
            workflow_selector=self.workflow_selector,
            reasoning_engine=self.reasoning_engine,
            goal_planner=self.goal_planner,
            task_executor=self.executor,
        )

    def process_turn(self, user_input):
        """Handle one user turn consistently for voice and web clients."""
        if not isinstance(user_input, str) or not user_input.strip():
            raise ValueError("user_input must be a non-empty string")

        # The assistant is single-user; serialize access to its state and
        # speech buffer when the web server handles concurrent requests.
        with self._turn_lock:
            self.speaker.reset()
            original_input = user_input.strip()
            resolved_input = self.orchestrator.resolve_pending(original_input)
            self.memory.add_message("user", original_input)
            self.behavior_tracker.observe(resolved_input)
            self.profile_updater.update()

            if resolved_input.lower() in {"exit", "quit", "goodbye"}:
                result = {"handled": True, "action": "exit", "target": "",
                          "reply": "Goodbye!", "status": "exit"}
            else:
                event = self.user_model.observe_goal(resolved_input)
                if event and event["type"] in {"goal_added", "goal_exists"}:
                    reply = (
                        f"I've added '{event['goal']}' to your long-term goals."
                        if event["type"] == "goal_added"
                        else "I already know that's one of your long-term goals."
                    )
                    result = {"handled": True, "action": "goal", "target": event["goal"],
                              "reply": reply, "status": "completed"}
                else:
                    question, value = self.state.get_pending()
                    command = None
                    if question == "domain":
                        command = {"action": "conversation",
                                   "target": f"{value} in {resolved_input}"}
                        self.state.clear_pending()
                    result = self.core.process(resolved_input, command=command)

            spoken = "\n\n".join(self.speaker.messages)
            reply = spoken or result.get("reply")
            if result.get("status") == "failed":
                failure = "I couldn't complete that request."
                reply = f"{reply}\n\n{failure}" if reply else failure
                if spoken:
                    self.speaker.speak(failure)
            elif not reply:
                reply = "I couldn't complete that request."

            # Skills normally speak their own output. Speak replies created
            # here (e.g. goal updates and clarification requests) only once.
            if not spoken:
                self.speaker.speak(reply)
            self.memory.add_message("assistant", reply)
            result["reply"] = reply

            if self.memory.messages_since_summary >= 10:
                try:
                    conversation = self.memory.load_conversation()
                    summary = self.summarizer.summarize(conversation)
                    self.memory.save_summary(summary)
                    self.memory.trim_conversation()
                    self.memory.messages_since_summary = 0
                except Exception:
                    # The turn is already saved; summary failure must not make
                    # the client retry a successfully executed command.
                    logging.getLogger(__name__).warning("Conversation summarization failed")

            return result

    def run(self):
        self.listener.calibrate()
        self.speaker.speak("Jarvis online. How can I help you?")

        while True:
            user_input = self.listener.listen()
            if not user_input or not user_input.strip():
                continue
            result = self.process_turn(user_input)
            if result["status"] == "exit":
                break
