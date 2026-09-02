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

    # ---------------------------------
    # Handle learning quiz response
    # ---------------------------------

    def handle_learning_response(self, user_input):

        if not self.engine.learning_manager.is_waiting_for_answer():
            return False

        result = self.engine.learning_manager.evaluate_answer(
            user_input
        )

        if result is None:
            return False
 
        self.speaker.speak(
            result["message"]
)

        if result["status"] == "correct":

            self.speaker.speak(
                "Excellent! You've completed this lesson."
            )

    # Move to the next lesson
            lesson = self.engine.learning_manager.complete_current_lesson(
                "python"
            )

            if lesson:

                self.speaker.speak(
                    f"Next lesson: {lesson}"
                )

                content = self.engine.learning_manager.teach_current_lesson(
                    "python"
                )

                if content:
                    self.speaker.speak(content)

            else:

                self.speaker.speak(
                    "You've completed all the lessons!"
                )

        return True

    # ---------------------------------
    # Normal conversation
    # ---------------------------------

    def handle_learning_response(self, user_input):

        if not self.engine.learning_manager.is_waiting_for_answer():
            return False

        evaluation = self.engine.learning_manager.evaluate_answer(
            user_input
        )

        if not evaluation:
            return True

        result = evaluation["result"]

        self.speaker.speak(
            evaluation["feedback"]
        )

        if evaluation["hint"]:
            self.speaker.speak(
                f"Hint: {evaluation['hint']}"
            )

        return True

    # ---------------------------------
    # Main process
    # ---------------------------------

    def process(self, command, context):

        # ---------------------------------
        # 1. Active learning quiz
        # ---------------------------------

        if self.handle_learning_response(
            command["target"]
        ):
            return True

        # ---------------------------------
        # 2. Ambiguity detection
        # ---------------------------------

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

        self.memory.add_message(
            "assistant",
            reply
        )

        # ---------------------------------
        # 4. Conversation summarization
        # ---------------------------------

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

        # ---------------------------------
        # 5. Speak response
        # ---------------------------------

        self.speaker.speak(
            reply
        )

        return reply