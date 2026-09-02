import time
from brain.context_extractor import ContextExtractor
from brain.conversation_controller import ConversationController
from brain.prompt_builder import PromptBuilder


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

    def process(self, user_input, is_learning_request=False):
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