class CommunicationProfile:

    def __init__(self):

        self.tone = None

        self.feedback_style = None

    def update(self, key, value):

        if hasattr(self, key):

            setattr(self, key, value)

    def get(self):

        return {

            "tone": self.tone,

            "feedback_style": self.feedback_style

        }