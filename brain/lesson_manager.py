from brain.python_curriculum import PYTHON_CURRICULUM


class LessonManager:

    def __init__(self):
        self.curriculum = PYTHON_CURRICULUM

    def find_lesson(self, text):

        text = text.lower()

        for lesson in self.curriculum:

            if lesson in text:
                return lesson

        return None

    def compare(self, current_lesson, requested_lesson):

        if current_lesson is None:
            return "start"

        if requested_lesson is None:
            return "unknown"

        current_index = self.curriculum.index(current_lesson)
        requested_index = self.curriculum.index(requested_lesson)

        if requested_index == current_index:
            return "current"

        if requested_index < current_index:
            return "previous"

        return "future"

    def cancel_quiz(self):
        self.quiz_question = None
        self.quiz_lesson = None
        self.waiting_for_answer = False