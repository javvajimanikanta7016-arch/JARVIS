from utils.local_store import LocalStore


class NoteManager:
    def __init__(self):
        self.file = "notes/notes.json"
        self.store = LocalStore(self.file)
        self.store.initialize([])

    def add_note(self, note):
        self.store.update(lambda notes: notes.append(note))

    def get_notes(self):
        return self.store.read()

    def find_notes(self, keyword):
        return [note for note in self.get_notes() if keyword.lower() in note.lower()]
