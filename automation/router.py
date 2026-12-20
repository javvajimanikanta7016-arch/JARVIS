from brain import ambiguity_detector

from skills.app_skill import AppSkill
from skills.search_skill import SearchSkill
from skills.note_skill import NoteSkill
from skills.memory_skill import MemorySkill
from skills.conversation_skill import ConversationSkill
from skills.learning_skill import LearningSkill


class Router:

    def __init__(
        self,
        speaker,
        llm,
        context_manager,
        state_manager,
        session_manager,
        ambiguity_detector,
        memory,
        summarizer,
        learning_manager,
        orchestrator
    ):

        self.speaker = speaker
        self.state_manager = state_manager
        self.session_manager = session_manager
        self.ambiguity_detector = ambiguity_detector

        # ---------------------------------
        # Learning skill
        # ---------------------------------

        self.learning_skill = LearningSkill(
            speaker,
            learning_manager,
            self.session_manager
        )

        # ---------------------------------
        # All skills
        # ---------------------------------

        self.skills = [

            AppSkill(
                speaker
            ),

            SearchSkill(
                speaker
            ),

            NoteSkill(
                speaker
            ),

            MemorySkill(
                speaker
            ),

            self.learning_skill,

            ConversationSkill(
                orchestrator
            )
        ]

    # ---------------------------------
    # ROUTE COMMAND
    # ---------------------------------

    def handle(self, command):

        # ---------------------------------
        # Quiz answer has highest priority
        # ---------------------------------
        #
        # If Jarvis is currently waiting
        # for an answer to a quiz question,
        # do NOT let the normal capability
        # system interpret the answer.
        #
        # Example:
        #
        # Jarvis:
        # "How do you create an empty list?"
        #
        # User:
        # "Using square brackets"
        #
        # This must go directly to
        # LearningSkill.
        # ---------------------------------

        if self.learning_skill.learning_manager.is_waiting_for_answer():

            result = self.learning_skill.execute(command)
            if result:
                return result

        # ---------------------------------
        # Normal skill routing
        # ---------------------------------

        for skill in self.skills:

            result = skill.execute(command)

            if result:
                return result

        # ---------------------------------
        # No skill handled the command
        # ---------------------------------

        return False