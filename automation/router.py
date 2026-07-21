from automation.app_controller import AppController
from automation.web_controller import WebController
from automation.search_controller import SearchController


class Router:

    def __init__(self, speaker):

        self.speaker = speaker

        self.apps = AppController()
        self.web = WebController()
        self.search = SearchController()

    def handle(self, command):

        action = command["action"]
        target = command["target"]

        if action == "open":

            self.speaker.speak(f"Opening {target}.")
            if self.apps.open_app(target):
                return True
            
            self.speaker.speak(f"Opening {target}.")
            if self.web.open_website(target):
                return True

            self.speaker.speak(f"I couldn't find {target}.")
            return True

        elif action == "search":

            self.search.search_google(target)

            self.speaker.speak(f"Searching for {target}")

            return True

        return False