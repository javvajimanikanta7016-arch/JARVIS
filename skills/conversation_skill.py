from brain.conversation_engine import ConversationEngine


class ConversationSkill:

    def __init__(self, speaker, llm, context_manager):

        self.speaker = speaker

        self.engine = ConversationEngine(
            llm,
            context_manager
        )

    def execute(self, command):

        if command["action"] != "conversation":
            return False

        reply = self.engine.process(
            command["target"]
        )

        self.speaker.speak(reply)

        return True