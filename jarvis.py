from brain.llm import LLMClient
from audio.listener import Listener
from audio.speaker import Speaker
from automation.app_controller import AppController


class Jarvis:

    def __init__(self):
        self.listener = Listener()
        self.speaker = Speaker()
        self.brain = LLMClient("qwen3:4b")
        self.apps = AppController()

    def run(self):

        self.speaker.speak(
            "Jarvis online. How can I help you?"
        )

        while True:

            user_input = self.listener.listen()

            if not user_input:
                continue

            if user_input.lower() in [
                "exit",
                "quit",
                "goodbye",
            ]:
                self.speaker.speak("Goodbye!")
                break

            if "open notepad" in user_input.lower():
                self.apps.open_notepad()
                self.speaker.speak("Opening Notepad.")
                continue

            reply = self.brain.ask(user_input)

            self.speaker.speak(reply)