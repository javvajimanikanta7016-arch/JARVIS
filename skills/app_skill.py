from automation.app_controller import AppController
from automation.web_controller import WebController


class AppSkill:

    def __init__(self, speaker):
        self.speaker = speaker
        self.apps = AppController()
        self.web = WebController()

    def execute(self, command):

        if command.get("action") != "open":
            return False

        target = command.get("target")

        if self.apps.open_app(target):
            self.speaker.speak(f"Opening {target}")
            return True

        if self.web.open_website(target):
            self.speaker.speak(f"Opening {target}")
            return True

        self.speaker.speak(f"I couldn't find {target}")

        return True