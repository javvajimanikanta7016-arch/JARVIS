class ConversationOrchestrator:

    def __init__(
        self,
        conversation_engine,
        ambiguity_detector,
        pending_request,
        state_manager,
        session_manager,
        learning_planner,
        memory,
        summarizer,
        speaker
    ):

        self.engine = conversation_engine
        self.ambiguity = ambiguity_detector
        self.pending = pending_request
        self.state = state_manager
        self.session = session_manager
        self.learning = learning_planner
        self.memory = memory
        self.summarizer = summarizer
        self.speaker = speaker


    def resolve_pending(self, user_input):
        if not self.pending.has_pending():
            return user_input

        answer = user_input.lower()
        options = [
            "python",
            "c++",
            "java",
            "ai",
            "mathematics",
        ]

        if answer in options:

            original = self.pending.get()

            self.pending.clear()

            return f"{original} in {answer}"

        return user_input

    def handle_ambiguity(self, command, context):

        result = self.ambiguity.detect(
            command["target"],
            context
        )

        if result["clarify"]:

            self.pending.set(
                command["target"]
            )

            return {
                "clarify": True,
                "message":
                    f"Are you asking about {result['term']} "
                    "in Python, C++, Java, AI, or Mathematics?"
            }

        return {
            "clarify": False
        }

    def handle_coversation(self, user_input):

        return self.engine.process(user_input)

    def process(self, command, context):

        result = self.handle_ambiguity(
            command,
            context
        )

        if result["clarify"]:

            self.speaker.speak(
                result["message"]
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