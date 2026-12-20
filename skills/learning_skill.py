class LearningSkill:

    def __init__(
        self,
        speaker,
        learning_manager,
        session_manager
    ):

        self.speaker = speaker
        self.learning_manager = learning_manager
        self.session = session_manager

    def execute(self, command):

        text = command["target"].lower().strip()

    # ---------------------------------
    # QUIZ ANSWER
    # ---------------------------------

        if self.learning_manager.is_waiting_for_answer():

    # If the user clearly started a new request,
    # don't treat it as the quiz answer.
            if command.get("action") in {"open", "search"} or self.looks_like_new_request(text):

                self.learning_manager.clear_quiz()

                return False

            result = self.learning_manager.evaluate_answer(text)

            if result is None:
                return True

        # ---------------------------------
        # Speak evaluator feedback
        # ---------------------------------

            self.speaker.speak(
                result["message"]
            )

        # ---------------------------------
        # Correct answer
        # ---------------------------------

            if result["status"] == "correct":

                self.speaker.speak(
                    "Excellent! You've completed this lesson."
                )

                session = self.session.get()

                if session is None:
                    return True

                subject = session.subject

                next_lesson = (
                    self.learning_manager
                    .complete_current_lesson(subject)
                )

                if next_lesson:

                    self.speaker.speak(
                        f"Next lesson: {next_lesson}"
                    )

                    content = (
                        self.learning_manager
                        .teach_current_lesson(subject)
                    )

                    if content:
                        self.speaker.speak(
                            content
                        )

                else:

                    self.speaker.speak(
                        "You've completed all the lessons!"
                    )

                return True

        # ---------------------------------
        # Partial answer
        # ---------------------------------

            if result["status"] == "partial":

                # Keep quiz active.
                self.speaker.speak(
                    "You can try answering again."
                )

                return True

        # ---------------------------------
        # Wrong answer
        # ---------------------------------

            if result["status"] == "wrong":

                # Keep quiz active.
                self.speaker.speak(
                    "Let's try that again."
                )

                return True

        # ---------------------------------
        # Unexpected evaluator response
        # ---------------------------------

            return True

    # ---------------------------------
    # NORMAL LEARNING COMMANDS
    # ---------------------------------

        if command["action"] != "learning":
            return False

    # ---------------------------------
    # Continue lesson
    # ---------------------------------

        if text in [
            "next",
            "continue",
            "more",
            "go on"
        ]:

            section = (
                self.learning_manager
                .next_section()
            )

            if section is None:

                self.speaker.speak(
                    "That lesson is finished. "
                    "Say 'finished' to take the quiz."
                )

            else:

                self.speaker.speak(
                    section
                )

            return True

    # ---------------------------------
    # FINISH CURRENT LESSON
    # ---------------------------------

        # ---------------------------------
        # FINISH CURRENT LESSON
        # ---------------------------------

        if text in [
            "finished",
            "done",
            "completed"
        ]:

            session = self.session.get()

            if session is None:

                self.speaker.speak(
                    "There isn't an active lesson."
                )

                return True

            lesson = session.lesson

            question = (
                self.learning_manager
                .generate_quiz(lesson)
            )

            if question is None:

                self.speaker.speak(
                    "I couldn't generate the quiz. "
                    "Please try again."
                )

                return True

            self.speaker.speak(
                "Excellent. Let's check your understanding."
            )

            self.speaker.speak(
                question
            )

            return True

        # ---------------------------------
        # START / RESUME LEARNING
        # ---------------------------------

        if "python" in text:
            subject = "python"
        else:
            self.speaker.speak(
                "I don't know which subject you want to learn yet."
            )
            return True

        # Try to resume first
        lesson = self.learning_manager.resume_learning(subject)

        # If nothing is active, start a new learning path
        if lesson is None:
            lesson = self.learning_manager.start_learning(subject)

        if lesson is None:
            self.speaker.speak(
                f"I don't have a roadmap for {subject}."
            )
            return True

        content = self.learning_manager.teach_current_lesson(subject)

        self.speaker.speak(content)

        return True

    def looks_like_new_request(self, text):

        new_request_patterns = [
            "what is ",
            "who is ",
            "where is ",
            "when is ",
            "why is ",
            "how is ",
            "how do ",
            "how can ",
            "tell me about ",
            "open ",
            "search ",
            "play ",
            "calculate ",
            "what's ",
            "who's ",
            "where's ",
        ]

        return any(
            text.startswith(pattern)
            for pattern in new_request_patterns
        )