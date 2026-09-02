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