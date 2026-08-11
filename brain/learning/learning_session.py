class LearningSession:

    def __init__(self):
        self.active = False
        self.subject = None
        self.lesson = None

    def start(self, subject, lesson):
        self.active = True
        self.subject = subject
        self.lesson = lesson

    def end(self):
        self.active = False
        self.subject = None
        self.lesson = None

    def is_active(self):
        return self.active

    def current(self):
        if not self.active:
            return None

        return {
            "subject": self.subject,
            "lesson": self.lesson
        }

    def update_lesson(self, lesson):
        self.lesson = lesson