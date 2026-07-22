import json
import os


class NoteManager:

    def __init__(self):

        self.file = "notes/notes.json"

        if not os.path.exists("notes"):
            os.makedirs("notes")

        if not os.path.exists(self.file):
            with open(self.file, "w") as f:
                json.dump([], f, indent=4)

    def add_note(self, note):

        with open(self.file, "r") as f:
            notes = json.load(f)

        notes.append(note)

        with open(self.file, "w") as f:
            json.dump(notes, f, indent=4)

    def get_notes(self):

        with open(self.file, "r") as f:
            return json.load(f)
    def find_notes(self, keyword):

        with open(self.file, "r") as f:
            notes = json.load(f)

        results = []

        for note in notes:
            if keyword.lower() in note.lower():
                results.append(note)

        return results