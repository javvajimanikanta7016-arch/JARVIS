import time
from brain.context_extractor import ContextExtractor
from brain.conversation_controller import ConversationController
from brain.prompt_builder import PromptBuilder


class ConversationEngine:

    def __init__(self, llm, context_manager,memory,learning_manager):

        self.llm = llm
        self.context = context_manager
        self.memory = memory
        self.learning_manager = learning_manager

        self.extractor = ContextExtractor()
        self.controller = ConversationController(
            context_manager
        )
        self.prompt_builder = PromptBuilder()

    def process(self, user_input, include_learning=False):

        t = time.perf_counter()

        context = self.extractor.extract(
            user_input,
            self.context
         )

        print(f"ContextExtractor: {time.perf_counter() - t:.3f}s")

        self.controller.update_context(context)

        t = time.perf_counter()

        memory = self.memory.semantic_recall(user_input)

        print(f"SemanticMemory: {time.perf_counter() - t:.3f}s")

        t = time.perf_counter()

        summary = self.memory.load_summary()

        print(f"LoadSummary: {time.perf_counter() - t:.3f}s")

        learning = self.learning_manager.get_active_lesson()

        learning = None

        if include_learning:
            learning = self.learning_manager.get_active_lesson()

        # -----------------------------------
        # ALWAYS build the prompt
        # -----------------------------------

        t = time.perf_counter()

        prompt = self.prompt_builder.build(
            user_input,
            memory,
            summary,
            self.context,
            learning
        )

        print(f"PromptBuilder: {time.perf_counter() - t:.3f}s")

        # -----------------------------------
        # ALWAYS call the LLM
        # -----------------------------------

        t = time.perf_counter()

        reply = self.llm.ask_once(prompt)

        print(f"LLM: {time.perf_counter() - t:.3f}s")

        return reply