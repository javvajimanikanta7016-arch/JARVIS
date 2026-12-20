"""Manual diagnostic; not run during automated test collection."""

if __name__ == "__main__":
    from audio.speaker import Speaker

    speaker = Speaker()

    speaker.speak("Hello, I am Jarvis.")
