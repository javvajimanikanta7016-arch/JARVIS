from skills.app_skill import AppSkill
from skills.search_skill import SearchSkill
from skills.note_skill import NoteSkill
from skills.memory_skill import MemorySkill


class Router:

    def __init__(self, speaker):
        self.speaker = speaker
        self.skills = [
            AppSkill(speaker),
            SearchSkill(speaker),
            NoteSkill(speaker),
            MemorySkill(speaker)
        ]

    def handle(self, command):

        for skill in self.skills:

            if skill.execute(command):
               return True

        return False