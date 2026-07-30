class BehaviorProfile:

    def __init__(self):

        self.habits = []
        self.patterns = []
        self.curiosity_level = None

    def update(self, key, value):

        if hasattr(self, key):
            setattr(self, key, value)

    def get(self):

        return {
            "habits": self.habits,
            "patterns": self.patterns,
            "curiosity_level": self.curiosity_level
        }