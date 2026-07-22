from brain.llm import LLMClient

llm = LLMClient("qwen3:4b")

print(llm.ask_once("Say only: Hello"))