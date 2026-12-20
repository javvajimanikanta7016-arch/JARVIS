class TurnSpeaker:
    """Forward speech and collect the messages produced by one assistant turn."""

    def __init__(self, speaker):
        self.speaker = speaker
        self.messages = []

    def reset(self):
        self.messages.clear()

    def speak(self, text):
        if isinstance(text, str) and text.strip():
            self.messages.append(text.strip())
        self.speaker.speak(text)
