from datetime import datetime
from pathlib import Path

from filelock import FileLock

from memory.memory_search import MemorySearch
from utils.local_store import LocalStore, atomic_write


class MemoryManager:
    def __init__(self):
        self.user_file = "memory/user_memory.json"
        self.conversation_file = "memory/conversation_memory.json"
        self.summary_file = "memory/conversation_summary.txt"
        self.search = MemorySearch()
        self.messages_since_summary = 0
        self.user_store = LocalStore(self.user_file)
        self.conversation_store = LocalStore(self.conversation_file)
        self.user_store.initialize({})
        self.conversation_store.initialize([])
        self.summary_lock = FileLock(self.summary_file + ".lock")
        with self.summary_lock:
            if not Path(self.summary_file).exists():
                atomic_write(self.summary_file, "")

    def load_user_memory(self):
        return self.user_store.read()

    def get_all_memories(self):
        return [{"key": key, "value": value}
                for key, value in self.load_user_memory().items()]

    def save_user_memory(self, memory):
        self.user_store.write(memory)

    def remember(self, key, value):
        self.user_store.update(lambda memory: memory.__setitem__(key, value))

    def recall(self, key):
        return self.load_user_memory().get(key)

    def semantic_recall(self, query):
        return self.search.find_best_match(query, self.get_all_memories())

    def add_message(self, role, text):
        def add(conversation):
            conversation.append({
                "role": role, "text": text,
                "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            })
            del conversation[:-20]
        self.conversation_store.update(add)
        self.messages_since_summary += 1

    def load_conversation(self):
        return self.conversation_store.read()

    def save_summary(self, summary):
        with self.summary_lock:
            atomic_write(self.summary_file, summary)

    def load_summary(self):
        with self.summary_lock:
            return Path(self.summary_file).read_text(encoding="utf-8")

    def trim_conversation(self, keep_last=8):
        def trim(conversation):
            if keep_last <= 0:
                conversation.clear()
            else:
                del conversation[:-keep_last]
        self.conversation_store.update(trim)
