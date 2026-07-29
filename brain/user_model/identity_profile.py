class IdentityProfile:

    def __init__(self):

        self.name = None

        self.education = None

        self.occupation = None

        self.languages = []

    def update(self, key, value):

        if hasattr(self, key):

            setattr(self, key, value)

    def get(self):

        return {

            "name": self.name,

            "education": self.education,

            "occupation": self.occupation,

            "languages": self.languages

        }