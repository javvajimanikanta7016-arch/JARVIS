"""Manual diagnostic; not run during automated test collection."""

if __name__ == "__main__":
    import pyttsx3

    engine = pyttsx3.init()

    engine.say("Hello, this is a test.")
    engine.runAndWait()
