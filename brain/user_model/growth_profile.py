class GrowthProfile:

    def __init__(self):

        self.milestones = []

        self.achievements = []

    def update(self, key, value):

        if hasattr(self, key):

            setattr(self, key, value)

    def get(self):

        return {

            "milestones": self.milestones,

            "achievements": self.achievements

        }