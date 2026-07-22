from memory.memory_manager import MemoryManager


class MemorySkill:

    def __init__(self, speaker):
        self.speaker = speaker
        self.memory = MemoryManager()

    def execute(self, command):

        action = command.get("action")

        if action == "remember":

            key = command.get("key")
            value = command.get("value")

            self.memory.remember(key, value)

            self.speaker.speak("I'll remember that.")

            return True

        elif action == "recall":

            key = command.get("key")

            value = self.memory.recall(key)

            if value:
                self.speaker.speak(f"Your {key.replace('_', ' ')} is {value}.")
            else:
                self.speaker.speak("I don't remember that yet.")

            return True

        return False