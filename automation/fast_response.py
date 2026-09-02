class FastResponseRouter:
    """
    Handles extremely simple conversational messages
    without calling the LLM.
    """

    RESPONSES = {
        "hi": "Hi! How can I help?",
        "hello": "Hello! How can I help?",
        "hey": "Hey! How can I help?",
        "thanks": "You're welcome!",
        "thank you": "You're welcome!",
        "good morning": "Good morning! How can I help?",
        "good afternoon": "Good afternoon! How can I help?",
        "good evening": "Good evening! How can I help?",
        "good night": "Good night!",
    }

    @classmethod
    def get_response(cls, text):
        """
        Return a fast response for simple messages.

        Returns:
            str | None
            None means the message should go to the LLM.
        """
        if not text:
            return None

        normalized = " ".join(text.lower().strip().split())

        return cls.RESPONSES.get(normalized)
    