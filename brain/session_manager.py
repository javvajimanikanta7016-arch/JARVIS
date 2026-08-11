from brain.learning.learning_session import LearningSession


class SessionManager:

    def __init__(self):
        self.current = None

    # ------------------------
    # General sessions
    # ------------------------

    def start(self, session_type, **data):

        self.current = {
            "type": session_type,
            "status": "active",
            **data
        }

    # ------------------------
    # Learning session
    # ------------------------

    def start_learning(self, subject, lesson):

        session = LearningSession()
        session.start(subject, lesson)

        self.current = session

    # ------------------------

    def pause(self):

        if isinstance(self.current, dict):

            self.current["status"] = "paused"

        elif isinstance(self.current, LearningSession):

            self.current.active = False

    def resume(self):

        if isinstance(self.current, dict):

            self.current["status"] = "active"

        elif isinstance(self.current, LearningSession):

            self.current.active = True

    def clear(self):

        self.current = None

    def get(self):

        return self.current

    def is_active(self):

        if self.current is None:
            return False

        if isinstance(self.current, dict):

            return self.current["status"] == "active"

        return self.current.is_active()

    def update_lesson(self, lesson):

        if isinstance(self.current, LearningSession):

            self.current.update_lesson(lesson)

        elif isinstance(self.current, dict):

            self.current["lesson"] = lesson