import json
import os
from datetime import datetime
from memory.memory_search import MemorySearch

class MemoryManager:

    def __init__(self):

        self.user_file = "memory/user_memory.json"
        self.conversation_file = "memory/conversation_memory.json"
        self.summary_file = "memory/conversation_summary.txt"
        self.search = MemorySearch()

        self.messages_since_summary = 0

        if not os.path.exists(self.summary_file):
           with open(self.summary_file, "w") as file:
               file.write("")        

        if not os.path.exists(self.user_file):
            with open(self.user_file, "w") as file:
                json.dump({}, file, indent=4)

        if not os.path.exists(self.conversation_file):
            with open(self.conversation_file, "w") as file:
                json.dump([], file, indent=4)

    def load_user_memory(self):

        with open(self.user_file, "r") as file:
            return json.load(file)

    def get_all_memories(self):

        memory = self.load_user_memory()
        memories = []
        for key, value in memory.items():
            memories.append({"key": key, "value": value})
        return memories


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

    def semantic_recall(self,query):
        memories = self.get_all_memories()
        return self.search.find_best_match(query, memories)  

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

        self.messages_since_summary += 1

    def load_conversation(self):

        with open(self.conversation_file, "r") as file:
            return json.load(file)

    def save_summary(self, summary):

       with open(self.summary_file, "w", encoding="utf-8") as file:
           file.write(summary)


    def load_summary(self):

       with open(self.summary_file, "r", encoding="utf-8") as file:
            return file.read()


    def trim_conversation(self, keep_last=8):

       conversation = self.load_conversation()

       conversation = conversation[-keep_last:]

       with open(self.conversation_file, "w") as file:
           json.dump(conversation, file, indent=4)





        