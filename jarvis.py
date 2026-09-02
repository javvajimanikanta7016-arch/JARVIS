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

class Jarvis:

    def __init__(self, speaker = None):
        self.listener = Listener()
        self.speaker = speaker or Speaker()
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

    def run(self):

        self.listener.calibrate()

        self.speaker.speak(
            "Jarvis online. How can I help you?"
        )

        while True:

            user_input = self.listener.listen()

            user_input = self.orchestrator.resolve_pending(user_input)

            if not user_input:
                continue

            self.memory.add_message("user", user_input)

            self.behavior_tracker.observe(user_input)

            self.profile_updater.update()

            event = self.user_model.observe_goal(
                user_input
            )

            if event:

                if event["type"] == "goal_added":

                    self.speaker.speak(
                        f"I've added '{event['goal']}' to your long-term goals."
                    )
                    continue

                elif event["type"] == "goal_exists":

                    self.speaker.speak(
                        "I already know that's one of your long-term goals."
                    )
                    continue

            print("\n[User Model]")
            print(
                self.user_model.get_profile("communication")
            )

            if user_input.lower() in [
                "exit",
                "quit",
                "goodbye",
            ]:
                self.speaker.speak("Goodbye!")
                break

            # -------------------------
            # Parse command
            # -------------------------

            question, value = self.state.get_pending()

            if question == "domain":

                command = {
                    "action": "conversation",
                    "target": f"{value} in {user_input}"
                }

                self.state.clear_pending()

            else:

                command = self.parser.parse(user_input)

            if command:

                capability = self.capability_selector.select(
                    command
                )

                print(f"[Capability] {capability}")

                workflow = self.workflow_selector.select(
                    capability
                )

                print(f"[Workflow] {workflow}")

                reason = self.reasoning_engine.reason(
                    capability,
                    workflow,
                    command
                )

                self.reasoning_engine.display(reason)

                if not self.reasoning_engine.should_execute(
                    reason
                ):
                    self.speaker.speak(
                        "Could you please clarify your request?"
                    )
                    continue

                # -------------------------
                # Pause active learning
                # -------------------------

                thought = self.thought_engine.think(
                    command,
                    capability,
                    workflow
                )

                plan = self.goal_planner.create_plan(
                    command
                )

                # -------------------------
                # Start learning session
                # -------------------------

                self.executor.execute(plan)

                continue

            # -------------------------
            # Memory commands
            # -------------------------

            memory_command = self.memory_parser.parse(
                user_input
            )

            if memory_command:

                if memory_command["action"] == "remember":

                    self.memory.remember(
                        memory_command["key"],
                        memory_command["value"]
                    )

                    self.speaker.speak(
                        "I'll remember that."
                    )

                    continue

                elif memory_command["action"] == "recall":

                    value = self.memory.recall(
                        memory_command["key"]
                    )

                    if value:

                        self.speaker.speak(
                            f"Your {memory_command['key'].replace('_',' ')} is {value}."
                        )

                    else:

                        self.speaker.speak(
                            "I don't remember that yet."
                        )

                    continue

                elif memory_command["action"] == "note":

                    self.notes.add_note(
                        memory_command["text"]
                    )

                    self.speaker.speak(
                        "Note saved."
                    )

                    continue

                elif memory_command["action"] == "show_notes":

                    notes = self.notes.get_notes()

                    if not notes:

                        self.speaker.speak(
                            "You don't have any notes."
                        )

                    else:

                        for note in notes:
                            self.speaker.speak(note)

                    continue

                elif memory_command["action"] == "find_note":

                    notes = self.notes.find_notes(
                        memory_command["keyword"]
                    )

                    if not notes:

                        self.speaker.speak(
                            "I couldn't find any matching notes."
                        )

                    else:

                        for note in notes:
                            self.speaker.speak(note)

                    continue