class ConversationStateManager:

    def __init__(self):

        self.current_topic = None
        self.current_entity = None
        self.last_intent = None
        self.pending_question = None
        self.pending_value = None

    # -------------------------
    # Current Topic
    # -------------------------

    def set_topic(self, topic):
        self.current_topic = topic

    def get_topic(self):
        return self.current_topic

    # -------------------------
    # Current Entity
    # -------------------------

    def set_entity(self, entity):
        self.current_entity = entity

    def get_entity(self):
        return self.current_entity

    # -------------------------
    # Last Intent
    # -------------------------

    def set_intent(self, intent):
        self.last_intent = intent

    def get_intent(self):
        return self.last_intent

    # -------------------------
    # Pending Clarification
    # -------------------------

    def set_pending(self, question, value):

        self.pending_question = question
        self.pending_value = value

    def get_pending(self):

        return (
            self.pending_question,
            self.pending_value
        )

    def clear_pending(self):

        self.pending_question = None
        self.pending_value = None