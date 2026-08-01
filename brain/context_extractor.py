
class ContextExtractor:

    def __init__(self):
        pass

    def extract(self, user_input, context_manager):

        text = user_input.lower()

        topics = [
            "python",
            "photography",
            "jarvis",
            "ai",
            "programming",
            "machine learning",
        ]

        for topic in topics:

            if topic in text:

                return {
                    "has_context": True,
                    "topic": topic,
                    "subtopic": None
                }

        return {
            "has_context": False,
            "topic": None,
            "subtopic": None
        }