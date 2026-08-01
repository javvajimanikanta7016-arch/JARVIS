from brain.conversation_engine import ConversationEngine


class ConversationSkill:

    def __init__(
        self,
        speaker,
        llm,
        context_manager,
        memory,
        summarizer,
        learning_planner
    ):

        self.speaker = speaker

        self.engine = ConversationEngine(
            llm,
            context_manager,
            memory,
            learning_planner
        )

        self.memory = memory
        self.summarizer = summarizer

    def execute(self, command):

        if command["action"] != "conversation":
            return False

        reply = self.engine.process(
            command["target"]
        )

        self.memory.add_message(
            "assistant",
            reply
        )

        if self.memory.messages_since_summary >= 10:

            conversation = self.memory.load_conversation()

            summary = self.summarizer.summarize(
                conversation
            )

            self.memory.save_summary(
                summary
            )

            self.memory.trim_conversation()

            self.memory.messages_since_summary = 0

        self.speaker.speak(reply)

        return True