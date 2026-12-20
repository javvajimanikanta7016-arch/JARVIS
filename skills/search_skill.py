from automation.search_controller import SearchController


class SearchSkill:

    def __init__(self, speaker):
        self.speaker = speaker
        self.search = SearchController()

    def execute(self, command):

        if command.get("action") == "search":

            query = command.get("target")

            if not self.search.search_google(query):
                return False

            self.speaker.speak(f"Searching for {query}")

            return True

        return False