import time
from brain.context_extractor import ContextExtractor
from brain.conversation_controller import ConversationController
from brain.prompt_builder import PromptBuilder
from brain.self_knowledge_engine import SelfKnowledgeEngine
from brain.self_knowledge_evidence import SelfKnowledgeEvidence


class ConversationEngine:

    def __init__(self, llm, context_manager,memory,learning_manager,user_model):

        self.llm = llm
        self.context = context_manager
        self.memory = memory
        self.learning_manager = learning_manager
        self.user_model = user_model
        self.extractor = ContextExtractor()
        self.controller = ConversationController(
            context_manager
        )
        self.prompt_builder = PromptBuilder()
        self.self_knowledge = SelfKnowledgeEngine()
        self.self_evidence = SelfKnowledgeEvidence()

    def process(self, user_input, is_learning_request=False):

        # ==============================================
        # SELF-KNOWLEDGE FAST PATH
        # ==============================================

        direct_self_answer = self.self_knowledge.answer_direct(
            user_input
        )

        if direct_self_answer:
            self.memory.add_message(
                "assistant",
                direct_self_answer
            )
            return direct_self_answer

        self_question = self.self_knowledge.is_self_question(
            user_input
        )

        if self_question:
            print("[SelfKnowledge] Self-question detected.")

            self_prompt = self.self_evidence.format_for_llm(
                user_input
            )

            t = time.perf_counter()

            reply = self.llm.ask_once(
                self_prompt
            )

            print(
                f"[SelfKnowledge LLM]: "
                f"{time.perf_counter() - t:.3f}s"
            )

            self.memory.add_message(
                "assistant",
                reply
            )
            return reply

        # ==============================================
        # NORMAL CONVERSATION PATH
        # ==============================================

        t = time.perf_counter()

        context = self.extractor.extract(
            user_input,
            self.context
        )

        print(
            f"ContextExtractor: "
            f"{time.perf_counter() - t:.3f}s"
        )

        self.controller.update_context(context)

        t = time.perf_counter()

        memory = self.memory.semantic_recall(
            user_input
        )

        print(
            f"SemanticMemory: "
            f"{time.perf_counter() - t:.3f}s"
        )

        t = time.perf_counter()

        summary = self.memory.load_summary()

        print(
            f"LoadSummary: "
            f"{time.perf_counter() - t:.3f}s"
        )

        learning = (
            self.learning_manager.get_active_lesson()
        )

        t = time.perf_counter()

        user_profile = self.user_model.get_all()

        prompt = self.prompt_builder.build(
            user_input,
            memory,
            summary,
            self.context,
            learning,
            user_profile
        )

        print(
            f"PromptBuilder: "
            f"{time.perf_counter() - t:.3f}s"
        )

        t = time.perf_counter()

        reply = self.llm.ask_once(prompt)

        print("\n" + "=" * 60)
        print("FINAL PROMPT SENT TO LLM")
        print("=" * 60)
        print(prompt)
        print("=" * 60 + "\n")

        print(
            f"LLM: "
            f"{time.perf_counter() - t:.3f}s"
        )

        return reply