class LessonState:

    def __init__(self):

        self.sections = []

        self.index = 0

    def load(self, lesson):

        self.sections = lesson.split("\n\n# ")

        self.index = 0

    def has_next(self):

        return self.index < len(self.sections)

    def next(self):

        if not self.has_next():
            return None

        section = self.sections[self.index]

        self.index += 1

        if self.index == 1:
            return section

        return "# " + section