import speech_recognition as sr


class Listener:
    def __init__(self):
        self.recognizer = sr.Recognizer()

    def listen(self):
        with sr.Microphone() as source:

            print("\n🎤 Listening...")

            self.recognizer.adjust_for_ambient_noise(
                source,
                duration=1,
            )

            try:
                audio = self.recognizer.listen(
                    source,
                    timeout=5,
                    phrase_time_limit=8,
                )

                text = self.recognizer.recognize_google(audio)

                print(f"You: {text}")

                return text

            except sr.WaitTimeoutError:
                return ""

            except sr.UnknownValueError:
                return ""

            except sr.RequestError:
                return ""