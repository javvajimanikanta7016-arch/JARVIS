from brain.context_extractor import ContextExtractor
from brain.conversation_controller import ConversationController


class ConversationEngine:

    def __init__(self, llm, context_manager):

        self.llm = llm
        self.context = context_manager

        self.extractor = ContextExtractor(llm)
        self.controller = ConversationController(
            context_manager
        )

    def process(self, user_input):

        context = self.extractor.extract(
            user_input,
            self.context
        )

        self.controller.update_context(context)

        print(context)
        print("Current Topic:", self.context.get_topic())
        print("Current Subtopic:", self.context.get_subtopic())

        return self.llm.ask(user_input)