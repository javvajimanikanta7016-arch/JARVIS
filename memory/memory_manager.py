import json
import os
from datetime import datetime

class MemoryManager:

    def __init__(self):

        self.user_file = "memory/user_memory.json"
        self.conversation_file = "memory/conversation_memory.json"

        if not os.path.exists(self.user_file):
            with open(self.user_file, "w") as file:
                json.dump({}, file, indent=4)

        if not os.path.exists(self.conversation_file):
            with open(self.conversation_file, "w") as file:
                json.dump([], file, indent=4)

    def load_user_memory(self):

        with open(self.user_file, "r") as file:
            return json.load(file)

    def save_user_memory(self, memory):

        with open(self.user_file, "w") as file:
            json.dump(memory, file, indent=4)

    def remember(self, key, value):

        memory = self.load_user_memory()

        memory[key] = value

        self.save_user_memory(memory)

    def recall(self, key):

        memory = self.load_user_memory()

        return memory.get(key)

    # -------------------------
    # CONVERSATION MEMORY
    # -------------------------

    def add_message(self, role, text):

        with open(self.conversation_file, "r") as file:
            conversation = json.load(file)

        conversation.append({
            "role": role,
            "text": text,
            "time":datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })

        conversation = conversation[-20:]

        with open(self.conversation_file, "w") as file:
            json.dump(conversation, file, indent=4)

    def load_conversation(self):

        with open(self.conversation_file, "r") as file:
            return json.load(file)