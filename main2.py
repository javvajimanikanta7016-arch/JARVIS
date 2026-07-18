from brain.llm import LLMClient
from audio.listener import Listener
from audio.speaker import Speaker


def main():
    listener = Listener()
    jarvis = LLMClient("qwen3:4b")
    speaker = Speaker()

    speaker.speak("Hello! I am Jarvis. How can I help you?")

    while True:
        user_input = listener.listen()

        if not user_input:
            continue

        if user_input.lower() in ["exit", "quit", "goodbye"]:
            speaker.speak("Goodbye! Have a great day.")
            break

        reply = jarvis.ask(user_input)
        speaker.speak(reply)


if __name__ == "__main__":
    main()
