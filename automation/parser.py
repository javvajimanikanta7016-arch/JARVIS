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

        words = text.lower().split()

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

        target = " ".join(words[index + 1:])

        return {
            "action": action,
            "target": target
        }