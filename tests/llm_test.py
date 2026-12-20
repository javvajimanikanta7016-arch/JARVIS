"""Manual diagnostic; not run during automated test collection."""

if __name__ == "__main__":
    from brain.llm import LLMClient

    llm = LLMClient("qwen3:4b")

    print(llm.ask_once("Say only: Hello"))
