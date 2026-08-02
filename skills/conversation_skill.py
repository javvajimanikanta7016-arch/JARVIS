from brain.conversation_engine import ConversationEngine


class ConversationSkill:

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
        learning_planner
    ):

        self.speaker = speaker
        self.state_manager = state_manager
        self.session_manager = session_manager
        self.ambiguity_detector = ambiguity_detector

        self.engine = ConversationEngine(
            llm,
            context_manager,
            session_manager,
            memory,
            learning_planner
        )

        self.memory = memory
        self.summarizer = summarizer

    def execute(self, command):

        if command["action"] != "conversation":
            return False

        result = self.ambiguity_detector.detect(
            command["target"],
            self.engine.context
        )

        if result["clarify"]:

            self.state_manager.set_pending(
                "domain",
                result["term"]
            )

            self.speaker.speak(
                f"Are you asking about {result['term']} in Python, C++, Java, AI, or Mathematics?"
            )

            return True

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