from unicodedata import name

from brain.llm import LLMClient
from audio.listener import Listener
from audio.speaker import Speaker
from automation.app_controller import AppController
from automation.web_controller import WebController
from automation.search_controller import SearchController
from automation.parser import CommandParser
from automation.router import Router
from memory.memory_manager import MemoryManager
from memory.memory_parser import MemoryParser

class Jarvis:

    def __init__(self):
        self.listener = Listener()
        self.speaker = Speaker()
        self.brain = LLMClient("qwen3:4b")
        self.parser = CommandParser()
        self.memory_parser = MemoryParser()
        self.router = Router(self.speaker)
        self.memory = MemoryManager()


    def run(self):

        self.speaker.speak(
            "Jarvis online. How can I help you?"
        )

        while True:

            user_input = self.listener.listen()

            if not user_input:
                continue
            self.memory.add_message("user", user_input)
            
            if user_input.lower() in [
                "exit",
                "quit",
                "goodbye",
            ]:
                self.speaker.speak("Goodbye!")
                break

            command = self.parser.parse(user_input)

            if command:
                if self.router.handle(command):
                    continue

            memory_command = self.memory_parser.parse(user_input)
            print(memory_command)

            if memory_command:
                if memory_command["action"] == "remember":
                    self.memory.remember(
                        memory_command["key"],
                        memory_command["value"]
                    )
                    self.speaker.speak("I'll remember that.")
                    continue
                elif memory_command["action"] == "recall":
                    value = self.memory.recall(memory_command["key"])
                    if value:
                        self.speaker.speak(
                            f"Your {memory_command['key'].replace('_', ' ')} is {value}."
                        )
                    else:
                        self.speaker.speak("I don't remember that yet.")
                    continue

            reply = self.brain.ask(user_input)
            self.memory.add_message("assistant", reply)

            self.speaker.speak(reply)