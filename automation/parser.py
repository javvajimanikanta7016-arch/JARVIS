COMMANDS = {
    "open": "open",
    "launch": "open",
    "start": "open",

    "search": "search",
    "find": "search",
    "google": "search"
}



class CommandParser:

    def parse(self, text):

        EDGE_PUNCTUATION = ".,!?;:"

        words = [
            word.strip(EDGE_PUNCTUATION).lower()
            for word in text.split()
        ]

        words = [
            word
            for word in words
            if word
        ]

        lower_text = text.lower().strip()

        self_knowledge_patterns = [
            "how does jarvis",
            "how do you",
            "how were you",
            "how are you built",
            "what does jarvis",
            "what is your architecture",
            "what is your code",
            "when were you born",
            "what was your first commit",
            "what is your latest commit",
        ]

        if any(
            pattern in lower_text
            for pattern in self_knowledge_patterns
        ):
            return {
                "action": "conversation",
                "target": text
            }

        learning_keywords = [

            "learn",
            "lesson",
            "start lesson",
            "continue lesson",
            "resume lesson",

            "finished",
            "done",
            "completed",
        ]

        if any(keyword in text.lower() for keyword in learning_keywords):
            return {
                "action": "learning",
                "target": text
            }

        action = None
        index = -1

        for i, word in enumerate(words):
            if word in COMMANDS:
                action = COMMANDS[word]
                index = i
                break

        if action is None:
            return {
                "action": "conversation",
                "target": text
            }

        target = " ".join(words[index + 1:]).strip()

        return {
            "action": action,
            "target": target
    }