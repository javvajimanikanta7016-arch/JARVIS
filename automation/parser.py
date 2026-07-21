class CommandParser:

    def parse(self, text):

        text = text.lower().strip()

        if "open" in text:

            target = text.split("open", 1)[1].strip()

            return {
                "action": "open",
                "target": target
            }

        if "search" in text:

            target = text.split("search", 1)[1].strip()

            return {
                "action": "search",
                "target": target
            }

        return None