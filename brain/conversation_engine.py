from brain.context_extractor import ContextExtractor
from brain.conversation_controller import ConversationController
from brain.prompt_builder import PromptBuilder

class ConversationEngine:

    def __init__(self, llm, context_manager,memory,learning_planner):

        self.llm = llm
        self.context = context_manager
        self.memory = memory
        self.learning_planner = learning_planner

        self.extractor = ContextExtractor(llm)
        self.controller = ConversationController(
            context_manager
        )
        self.prompt_builder = PromptBuilder()

    def process(self, user_input):

        context = self.extractor.extract(
            user_input,
            self.context
        )

        self.controller.update_context(context)
        memory = self.memory.semantic_recall(user_input)

        summary = self.memory.load_summary()
        learning = None

        if self.context.get_topic() == "python":

           lesson = self.learning_planner.current_topic("python")

           if lesson:

               learning = {
                    "subject": "python",
                    "lesson": lesson
               }

        prompt = self.prompt_builder.build(
            user_input,
            memory,
            summary,
            self.context,
            learning
        )


        return self.llm.ask_once(prompt)