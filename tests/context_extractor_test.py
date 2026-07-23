from brain.llm import LLMClient
from brain.context_extractor import ContextExtractor

llm = LLMClient("qwen3:4b")

extractor = ContextExtractor(llm)

result = extractor.extract("Open Chrome")

print(result)