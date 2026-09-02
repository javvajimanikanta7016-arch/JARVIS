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

        target = command.get("target", "").strip()

        if self.apps.open_app(target):
            reply = f"Opening {target}"
            self.speaker.speak(reply)
            return reply

        if self.web.open_website(target):
            reply = f"Opening {target}"
            self.speaker.speak(reply)
            return reply

        reply = f"I couldn't find {target}"
        self.speaker.speak(reply)

        return reply