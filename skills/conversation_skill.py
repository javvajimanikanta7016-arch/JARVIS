from brain.context_extractor import ContextExtractor


class ConversationSkill:

    def __init__(self, speaker,llm):
        self.speaker = speaker
        self.extractor = ContextExtractor(llm)

    def execute(self, command):

        if command["action"] != "conversation":
            return False

        print("Conversation detected")

        return True