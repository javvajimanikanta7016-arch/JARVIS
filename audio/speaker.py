import pyttsx3


class Speaker:
    def __init__(self):
        self.engine = pyttsx3.init()

    def speak(self, text: str):
        print(f"Jarvis: {text}")  # Helpful while developing
        self.engine.say(text)
        self.engine.runAndWait()