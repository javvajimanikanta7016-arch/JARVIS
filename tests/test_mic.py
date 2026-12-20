"""Manual diagnostic; not run during automated test collection."""

if __name__ == "__main__":
    import speech_recognition as sr


    print("=" * 50)
    print("JARVIS MICROPHONE TEST")
    print("=" * 50)

    recognizer = sr.Recognizer()

    try:

        with sr.Microphone() as source:

            print("🔧 Calibrating microphone...")
            recognizer.adjust_for_ambient_noise(
                source,
                duration=1
            )

            print("🎤 Say something...")
            print("Listening now...")

            audio = recognizer.listen(
                source,
                timeout=5,
                phrase_time_limit=8
            )

            print("🔍 Recognizing...")

            text = recognizer.recognize_google(audio)

            print()
            print("========================================")
            print("RECOGNIZED TEXT:")
            print(text)
            print("========================================")

    except sr.WaitTimeoutError:
        print("❌ No speech detected.")

    except sr.UnknownValueError:
        print("❌ Speech was detected, but Google could not understand it.")

    except sr.RequestError as e:
        print(f"❌ Google Speech Recognition error: {e}")

    except Exception as e:
        print(f"❌ Unexpected error: {type(e).__name__}: {e}")

    finally:
        print()
        print("TEST FINISHED")
