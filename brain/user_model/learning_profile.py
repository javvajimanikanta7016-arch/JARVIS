class LearningProfile:

    def __init__(self):

        self.learning_style = None
        self.skill_level = None
        self.favorite_examples = False
        self.favorite_projects = False
        self.pace = None

    def update(self, key, value):

        if hasattr(self, key):
            setattr(self, key, value)

    def get(self):

        return {
            "learning_style": self.learning_style,
            "skill_level": self.skill_level,
            "favorite_examples": self.favorite_examples,
            "favorite_projects": self.favorite_projects,
            "pace": self.pace
        }