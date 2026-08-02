class LearningSkill:

    def __init__(self, speaker, planner, session_manager):

        self.speaker = speaker
        self.planner = planner
        self.session = session_manager

    def execute(self, command):
        if command["action"] != "conversation":
            return False

        text = command["target"].lower()

        if text.startswith("learn "):
            subject = text.replace("learn", "").strip()

            if not self.planner.start_learning(subject):
                self.speaker.speak(f"I don't have a roadmap for {subject} yet.")
                return True

            lesson = self.planner.current_topic(subject)

            self.session.start_learning(subject, lesson)

            self.speaker.speak(
                f"Great! We'll start learning {subject.title()}. "
                f"Our first lesson is {lesson}."
            )

            return True

        if (
            "finished" in text
            or "completed" in text
            or "done" in text
        ):

            subject = "python"

            self.planner.complete_current(subject)

            lesson = self.planner.current_topic(subject)

            self.session.update_lesson(lesson)

            self.speaker.speak(
                f"Great job! Your next lesson is {lesson}."
            )

            return True

        return False