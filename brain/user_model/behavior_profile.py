class BehaviorProfile:

    def __init__(self):

        self.habits = []

        self.patterns = []

    def update(self, key, value):

        if hasattr(self, key):

            setattr(self, key, value)

    def get(self):

        return {

            "habits": self.habits,

            "patterns": self.patterns

        }