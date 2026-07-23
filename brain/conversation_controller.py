class ConversationController:

    def __init__(self, context_manager):
        self.context = context_manager

    def update_context(self, context):

        if not context["has_context"]:
            return

        if context["topic"] is not None:
            self.context.start_new_topic(
                context["topic"]
            )

        if context["subtopic"] is not None:
            self.context.set_subtopic(
                context["subtopic"]
            )