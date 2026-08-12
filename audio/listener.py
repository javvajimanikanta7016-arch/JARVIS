import re
import speech_recognition as sr


class Listener:

    def __init__(self):
        self.recognizer = sr.Recognizer()

        # Speech recognition tuning
        self.recognizer.dynamic_energy_threshold = True
        self.recognizer.pause_threshold = 0.8
        self.recognizer.phrase_threshold = 0.3
        self.recognizer.non_speaking_duration = 0.5

        # Common technical-word recognition mistakes
        self.corrections = {
            "tapoli": "tuple",
            "kabuli": "tuple",
            "tupple": "tuple",
            "tupal": "tuple",
            "tuples": "tuples",
        }

    def calibrate(self):
        print("🔧 Calibrating microphone...")

        with sr.Microphone() as source:
            self.recognizer.adjust_for_ambient_noise(
                source,
                duration=1
            )

        print("✅ Microphone calibrated.")

    def _clean_text(self, text):
        """
        Clean obvious speech-recognition mistakes.
        """

        text = text.strip()

        words = text.split()

        corrected_words = []

        for word in words:

            # Preserve punctuation
            match = re.match(
                r"^([^\w]*)([\w']+)([^\w]*)$",
                word
            )

            if match:

                prefix, core, suffix = match.groups()

                corrected = self.corrections.get(
                    core.lower(),
                    core
                )

                corrected_words.append(
                    prefix + corrected + suffix
                )

            else:
                corrected_words.append(word)

        return " ".join(corrected_words)

    def listen(self):

        with sr.Microphone() as source:

            print("\n🎤 Listening...")

            try:
                audio = self.recognizer.listen(
                    source,
                    timeout=5,
                    phrase_time_limit=8
                ) 

                print("🔍 Recognizing...")

                text = self.recognizer.recognize_google(audio)

                original_text = text
                text = self._clean_text(text)

                print(f"You: {text}")

                if text != original_text:
                    print(
                        f"🔧 Speech correction: "
                        f"{original_text} → {text}"
                    )

                return text

            except sr.WaitTimeoutError:
                return ""

            except sr.UnknownValueError:
                print("❌ Could not understand speech.")
                return ""

            except sr.RequestError as e:
                print(f"❌ Speech recognition error: {e}")
                return ""