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

    # ---------------------------------
    # Resolve pending clarification
    # ---------------------------------

    def resolve_pending(self, user_input):

        if not self.pending.has_pending():
            return user_input

        answer = user_input.lower().strip()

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

    # ---------------------------------
    # Handle ambiguity
    # ---------------------------------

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

    def process(self, command, context):

        result = self.handle_ambiguity(
            command,
            context
        )

        if result["clarify"]:

            self.speaker.speak(
            result["message"]
            )

            return result["message"]

        # ---------------------------------
        # 3. Normal conversation
        # ---------------------------------

        reply = self.engine.process(
            command["target"]
        )

        # Turn-level history and summarization are handled by Jarvis.

        self.speaker.speak(
            reply
        )

        return reply