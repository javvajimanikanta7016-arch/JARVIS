from brain.repository_search import RepositorySearch
from brain.self_knowledge_engine import SelfKnowledgeEngine


class SelfKnowledgeEvidence:

    MAX_FILES = 4
    MAX_CHARS_PER_FILE = 8000
    MAX_TOTAL_CHARS = 24000

    def __init__(self):
        self.search = RepositorySearch()
        self.engine = SelfKnowledgeEngine()

    def build(self, question):

        files = self.engine.find_relevant_files(
            question
        )[:self.MAX_FILES]

        evidence = []
        total_chars = 0

        for path in files:

            try:
                content = self.search.read_file(
                    path
                )

            except (
                OSError,
                ValueError,
                FileNotFoundError,
            ):
                continue

            if len(content) > self.MAX_CHARS_PER_FILE:
                content = (
                    content[:self.MAX_CHARS_PER_FILE]
                    + "\n...[file truncated]..."
                )

            remaining = (
                self.MAX_TOTAL_CHARS - total_chars
            )

            if remaining <= 0:
                break

            if len(content) > remaining:
                content = (
                    content[:remaining]
                    + "\n...[evidence truncated]..."
                )

            evidence.append({
                "file": path,
                "content": content,
            })

            total_chars += len(content)

        return {
            "question": question,
            "files": evidence,
            "total_characters": total_chars,
        }

    def format_for_llm(self, question):

        result = self.build(question)

        sections = []

        for item in result["files"]:

            sections.append(
                f"FILE: {item['file']}\n"
                f"{item['content']}"
            )

        evidence_text = "\n\n".join(sections)

        return (
    "You are explaining the actual implementation of JARVIS.\n"
    "Use the repository evidence below as the source of truth.\n"
    "Answer the user's question directly and clearly.\n"
    "Explain only behavior supported by the provided evidence.\n"
    "Do not invent files, modules, functions, settings, or behavior.\n"
    "Do not infer that a feature does not exist merely because it "
    "is absent from the retrieved files.\n"
    "Do not treat absence from the retrieved files as proof that a "
    "feature does not exist anywhere else in the repository.\n"
    "Do not make broad claims about the entire JARVIS system unless "
    "the evidence explicitly supports them.\n"
    "Do not praise or evaluate the implementation unless asked.\n"
    "When the retrieved evidence is incomplete, say that the "
    "retrieved files do not establish the missing detail.\n"
    "Keep the explanation focused and reasonably concise.\n\n"
    f"USER QUESTION:\n{question}\n\n"
    f"REPOSITORY EVIDENCE:\n{evidence_text}"
        )