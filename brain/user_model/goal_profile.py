class GoalProfile:

    def __init__(self):

        self.long_term = []

        self.short_term = []

    def update(self, key, value):

        if hasattr(self, key):

            setattr(self, key, value)

    def get(self):

        return {

            "long_term": self.long_term,

            "short_term": self.short_term

        }