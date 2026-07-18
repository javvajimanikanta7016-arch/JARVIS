def main():
    print("=" * 40)
    print("        JARVIS AI Assistant")
    print("=" * 40)
    print("System Started Successfully")


if __name__ == "__main__":
    main()

from brain.llm import LLMClient

jarvis = LLMClient("qwen3:4b")

while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit", "quit"]:
        print("Jarvis: Goodbye!")
        break

    response = jarvis.ask(user_input)
    print(f"Jarvis: {response}")