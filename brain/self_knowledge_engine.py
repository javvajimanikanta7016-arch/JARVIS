from brain.self_knowledge import SelfKnowledge

class SelfKnowledgeEngine:

    SELF_KEYWORDS = {
        "jarvis",
        "your architecture",
        "your code",
        "your source",
        "your repository",
        "your backend",
        "your frontend",
        "your implementation",
        "how were you built",
        "how are you built",
        "how do you work",
        "how does jarvis work",
        "what does jarvis do",
        "what is your architecture",
        "what is your code",
        "when were you born",
        "birth date",
        "birthday",
        "first commit",
        "latest commit",
        "who created you",
        "who created jarvis",
        "who is your creator",
        "who made you",
        "who built you",
        "who developed you",
        "your creator",
        "when are you created",
        "when were you created",
        "when was jarvis created",
        "when did jarvis start",
        "creation date",
    }

    SELF_ACTIONS = {
        "how do you",
        "how does jarvis",
        "how did you",
        "what do you",
        "what does jarvis",
    }

    def __init__(self):
        self.knowledge = SelfKnowledge()

    # ==================================================
    # DETECT SELF-KNOWLEDGE QUESTIONS
    # ==================================================

    def is_self_question(self, text):

        normalized = " ".join(
            text.lower().strip().split()
        )

        if "jarvis" in normalized:
            return True

        if any(
            keyword in normalized
            for keyword in self.SELF_KEYWORDS
        ):
            return True

        if any(
            phrase in normalized
            for phrase in self.SELF_ACTIONS
        ):
            self_related_terms = {
                "applications",
                "apps",
                "architecture",
                "code",
                "source",
                "backend",
                "frontend",
                "memory",
                "voice",
                "microphone",
                "commands",
                "files",
                "repository",
                "repo",
                "implementation",
                "work",
                "built",
            }

            return any(
                term in normalized
                for term in self_related_terms
            )

        return False

    # ==================================================
    # DIRECT FACTS
    # ==================================================

    def answer_direct(self, text):
        normalized = " ".join(text.lower().strip().split())

        # Answer identity questions directly.
        identity_phrases = (
            "who are you",
            "what are you",
            "what is your name",
            "what's your name",
            "introduce yourself",
        )

        if any(
            phrase in normalized
            for phrase in identity_phrases
        ):
            identity = self.knowledge.get_identity()

            name = identity.get("name", "JARVIS")
            system_type = identity.get(
                "type",
                "personal AI assistant",
            )

            return f"I'm {name}, your {system_type}."

        # Answer creator questions directly.
        creator_phrases = (
            "who created you",
            "who created jarvis",
            "who is your creator",
            "who made you",
            "who built you",
            "who developed you",
            "who is the creator of jarvis",
            "your creator",
        )

        if any(phrase in normalized for phrase in creator_phrases):
            creator = self.knowledge.get_identity().get("creator")

            if creator:
                return f"I was created by {creator}."

    # Keep the Git commit date separate from the project creation date.
        if "first commit" in normalized:
            first_commit = self.knowledge.repository.get_birth_date()

            if first_commit:
                return (
                    "My repository's first Git commit is dated "
                    f"{first_commit}."
                )

            return "I couldn't verify my repository's first Git commit date."

        if "latest commit" in normalized:
            latest = self.knowledge.get_repository().get("latest_commit")

            if latest:
                return (
                    f"My latest commit is '{latest['message']}' "
                    f"from {latest['date']}."
                )

            return "I couldn't verify my latest Git commit."

    # Answer creation-date and birthday questions from configured identity.
        creation_phrases = (
            "when were you born",
            "when is your birthday",
            "what is your birthday",
            "what's your birthday",
            "birth date",
            "birthday",
            "when are you created",
            "when were you created",
            "when was jarvis created",
            "when did jarvis start",
            "when was jarvis built",
            "creation date",
        )

        is_creation_question = any(
            phrase in normalized for phrase in creation_phrases
        ) or (
            "created" in normalized
            and ("when" in normalized or "date" in normalized)
        ) or (
            "born" in normalized
            and ("when" in normalized or "date" in normalized)
        )

        if is_creation_question:
            birth_date = self.knowledge.get_identity().get("birth_date")

            if birth_date:
                return (
                    f"According to my configured project identity, "
                    f"I was created on {birth_date}."
                )

        return None

    # ==================================================
    # BUILD SELF-KNOWLEDGE CONTEXT
    # ==================================================

    def build_context(self, text):

        repository = self.knowledge.get_repository()

        return {
            "question": text,
            "identity": self.knowledge.get_identity(),
            "architecture": self.knowledge.get_architecture(),
            "repository": repository,
        }

    def find_relevant_files(self, text):

        from brain.repository_search import RepositorySearch

        search = RepositorySearch()

        normalized = text.lower()

        query_groups = []

        if (
            "open" in normalized
            or "app" in normalized
            or "application" in normalized
            or "launch" in normalized
        ):
            query_groups.append({
                "queries": [
                    "AppController",
                    "AppSkill",
                    "open_app",
                ],
                "priority": {
                    "automation/app_controller.py": 10,
                    "skills/app_skill.py": 9,
                    "automation/router.py": 7,
                    "brain/jarvis_architecture.py": 5,
                },
            })

        if (
            "voice" in normalized
            or "microphone" in normalized
            or "speech" in normalized
        ):
            query_groups.append({
                "queries": [
                    "Listener",
                    "SpeechRecognition",
                    "microphone",
                ],
                "priority": {},
            })

        if "memory" in normalized:
            query_groups.append({
                "queries": [
                    "MemoryManager",
                    "memory",
                ],
                "priority": {},
            })

        if (
            "learning" in normalized
            or "lesson" in normalized
            or "quiz" in normalized
        ):
            query_groups.append({
                "queries": [
                    "LearningManager",
                    "LearningSkill",
                    "lesson",
                    "quiz",
                ],
                "priority": {},
            })

        if (
            "conversation" in normalized
            or "chat" in normalized
            or "llm" in normalized
        ):
            query_groups.append({
                "queries": [
                    "ConversationEngine",
                    "ConversationOrchestrator",
                    "ConversationSkill",
                    "LLMClient",
                ],
                "priority": {},
            })

        if not query_groups:
            query_groups.append({
                "queries": ["Jarvis"],
                "priority": {},
            })

        scores = {}

    # Files that describe or retrieve self-knowledge should not
    # dominate implementation questions.
        penalized_files = {
            "brain/self_knowledge.py",
            "brain/self_knowledge_engine.py",
            "brain/self_knowledge_evidence.py",
        }

        for group in query_groups:

            queries = group["queries"]
            priority = group["priority"]

            for query in queries:

                for path in search.search_content(query):

                    scores[path] = scores.get(path, 0) + 2

                for path in search.search_files(query):

                    scores[path] = scores.get(path, 0) + 1

        # Apply topic-specific priority.
        for group in query_groups:
            for path, bonus in group["priority"].items():
                if path in scores:
                    scores[path] += bonus

        # Penalize the self-knowledge machinery itself.
        for path in penalized_files:
            if path in scores:
                scores[path] -= 8

        ranked = sorted(
            scores.items(),
            key=lambda item: (-item[1], item[0]),
        )

        return [
            path
            for path, _score in ranked[:4]
        ]