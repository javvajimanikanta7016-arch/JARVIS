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

            if user_input.lower().startswith("open "):
                app_name = user_input[5:].strip().lower()

                if self.apps.open_app(app_name):
                    self.speaker.speak(f"Opening {app_name}.")
                else:
                    self.speaker.speak(f"I couldn't find {app_name}.")

                continue

            reply = self.brain.ask(user_input)

            self.speaker.speak(reply)