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
        #
        # IMPORTANT:
        # This must come BEFORE:
        #
        # if command["action"] != "learning"
        #
        # because the user's answer may be
        # classified as "conversation".
        # ---------------------------------

        if self.learning_manager.is_waiting_for_answer():

            result = self.learning_manager.evaluate_answer(
                text
            )

            if result is None:
                return True

            # ---------------------------------
            # Correct answer
            # ---------------------------------

            if result.strip().upper().startswith("CORRECT"):

                session = self.session.get()

                if session is None:

                    self.speaker.speak(
                        "There isn't an active lesson."
                    )

                    return True

                subject = session.subject

                lesson = (
                    self.learning_manager
                    .complete_current_lesson(subject)
                )

                if lesson:

                    content = (
                        self.learning_manager
                        .teach_current_lesson(subject)
                    )

                    self.speaker.speak(
                        "Correct! Excellent work."
                    )

                    self.speaker.speak(
                        f"Your next lesson is {lesson}."
                    )

                    self.speaker.speak(
                        content
                    )

                else:

                    self.speaker.speak(
                        f"Congratulations! You completed "
                        f"the entire {subject.title()} roadmap."
                    )

                    self.session.clear()

                return True

            # ---------------------------------
            # Wrong answer
            # ---------------------------------

            if result.strip().upper().startswith("WRONG"):

                self.speaker.speak(
                    "That's not quite right. "
                    "Let's review this concept and try again."
                )

                return True

            # ---------------------------------
            # Unexpected evaluator response
            # ---------------------------------

            self.speaker.speak(
                result
            )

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

            subject = session.subject
            lesson = session.lesson

            # ---------------------------------
            # Generate quiz
            # ---------------------------------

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

        lesson = (
            self.learning_manager
            .start_learning(subject)
        )

        if lesson is None:

            self.speaker.speak(
                f"I don't have a roadmap for {subject}."
            )

            return True

        content = (
            self.learning_manager
            .teach_current_lesson(subject)
        )

        self.speaker.speak(
            content
        )

        return True