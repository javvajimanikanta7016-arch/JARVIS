class InterestProfile:

    def __init__(self):

        self.interests = []

    def update(self, key, value):

        if hasattr(self, key):

            setattr(self, key, value)

    def get(self):

        return {

            "interests": self.interests

        }