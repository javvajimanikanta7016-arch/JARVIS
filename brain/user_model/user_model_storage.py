from utils.local_store import LocalStore


class UserModelStorage:
    def __init__(self, file_path="memory/user_model.json"):
        self.file_path = file_path
        self.store = LocalStore(file_path)

    def save(self, data):
        self.store.write(data)

    def load(self):
        # Corrupt data must be reported, not silently replaced with a default.
        with self.store.lock:
            if not self.store.path.exists():
                return None
            return self.store._read()
