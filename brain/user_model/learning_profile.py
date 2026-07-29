class LearningProfile:

    def __init__(self):

        self.learning_style = None

        self.skill_level = None

        self.preferences = []

    def update(self, key, value):

        if hasattr(self, key):

            setattr(self, key, value)

    def get(self):

        return {

            "learning_style": self.learning_style,

            "skill_level": self.skill_level,

            "preferences": self.preferences

        }