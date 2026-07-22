from notes.note_manager import NoteManager


class NoteSkill:

    def __init__(self, speaker):
        self.speaker = speaker
        self.notes = NoteManager()

    def execute(self, command):

        action = command.get("action")

        if action == "note":

            note = command.get("value")

            self.notes.add_note(note)

            self.speaker.speak("Note saved.")

            return True

        return False