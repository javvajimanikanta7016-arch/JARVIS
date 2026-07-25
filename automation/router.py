from skills.app_skill import AppSkill
from skills.search_skill import SearchSkill
from skills.note_skill import NoteSkill
from skills.memory_skill import MemorySkill
from skills.conversation_skill import ConversationSkill
from skills.learning_skill import LearningSkill

class Router:

    def __init__(self, speaker,llm,context_manager,
                 memory,summarizer,
                 learning_planner):
        self.speaker = speaker
        self.skills = [
            AppSkill(speaker),
            SearchSkill(speaker),
            NoteSkill(speaker),
            MemorySkill(speaker),
            LearningSkill(speaker, learning_planner),
            ConversationSkill(
                speaker,
                llm,
                context_manager,
                memory,
                summarizer,
                learning_planner
            )
        ]

    def handle(self, command):

        for skill in self.skills:

            if skill.execute(command):
               return True

        return False