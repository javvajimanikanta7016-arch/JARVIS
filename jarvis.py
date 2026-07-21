from unicodedata import name

from brain.llm import LLMClient
from audio.listener import Listener
from audio.speaker import Speaker
from automation.app_controller import AppController
from automation.web_controller import WebController
from automation.search_controller import SearchController
from automation.parser import CommandParser


class Jarvis:

    def __init__(self):
        self.listener = Listener()
        self.web = WebController()
        self.search = SearchController()
        self.speaker = Speaker()
        self.brain = LLMClient("qwen3:4b")
        self.apps = AppController()
        self.parser = CommandParser()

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

            command = self.parser.parse(user_input)
            print(command)
            if command:
              target = command["target"]

              if command["action"] == "open":

                if self.apps.open_app(target):
                   self.speaker.speak(f"Opening {target}.")
                   continue

                if self.web.open_website(target):
                   self.speaker.speak(f"Opening {target}.")
                   continue

                self.speaker.speak(f"I couldn't find {target}.")
                continue
              
              elif command["action"] == "search":

                target = command["target"]

                self.search.search_google(target)

                self.speaker.speak(f"Searching for {target}")

                continue

            reply = self.brain.ask(user_input)

            self.speaker.speak(reply)