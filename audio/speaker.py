import pyttsx3

class Speaker:
    def speak(self, text):
        print(f"Jarvis: {text}")

        engine = pyttsx3.init()   # NEW engine every time
        engine.say(text)
        engine.runAndWait()
        engine.stop()