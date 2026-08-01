class AmbiguityDetector:

    def __init__(self):

        self.ambiguous_words = {

            "variable",
            "variables",
            "loop",
            "loops",
            "function",
            "functions",
            "class",
            "classes",
            "object",
            "objects",
            "array",
            "arrays",
            "list",
            "lists",
            "dictionary",
            "dictionaries"
        }

    def detect(self, user_input, context_manager):

        text = user_input.lower()

        domains = [
            "python",
            "java",
            "c++",
            "ai",
            "mathematics",
        ]

        for domain in domains:
            if domain in text:
                return {
                    "clarify": False
                }

        # If we already know the topic,
        # no clarification is needed.

        if context_manager.get_topic():

            return {
                "clarify": False
            }

        for word in self.ambiguous_words:

            if word in text:

                return {

                    "clarify": True,

                    "term": word
                }

        return {

            "clarify": False
        }