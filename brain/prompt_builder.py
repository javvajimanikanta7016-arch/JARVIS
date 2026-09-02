import re


class PromptBuilder:

    # --------------------------------------------------
    # Casual conversation
    # --------------------------------------------------

    CASUAL_INPUTS = {
        "hi",
        "hello",
        "hey",
        "hi jarvis",
        "hello jarvis",
        "hey jarvis",
        "good morning",
        "good afternoon",
        "good evening",
        "good night",
        "thanks",
        "thank you",
        "ok",
        "okay",
        "cool",
        "nice",
    }

    # --------------------------------------------------
    # Words strongly associated with learning
    # --------------------------------------------------

    LEARNING_KEYWORDS = {
        "learn",
        "lesson",
        "teach",
        "explain",
        "tutorial",
        "quiz",
        "practice",
        "study",
        "understand",
        "definition",
        "concept",
        "inheritance",
        "polymorphism",
        "encapsulation",
        "abstraction",
        "class",
        "object",
        "python",
        "programming",
        "code",
        "operator",
        "operators",
        "variable",
        "variables",
        "function",
        "functions",
        "method",
        "methods",
        "example",
        "examples",
    }

    # --------------------------------------------------
    # Generic words that should NOT create a topic match
    # --------------------------------------------------

    STOP_WORDS = {
        "the",
        "a",
        "an",
        "and",
        "or",
        "but",
        "is",
        "are",
        "was",
        "were",
        "be",
        "to",
        "of",
        "in",
        "on",
        "for",
        "with",
        "about",
        "what",
        "why",
        "how",
        "when",
        "where",
        "who",
        "can",
        "could",
        "would",
        "should",
        "please",
        "me",
        "my",
        "you",
        "your",
        "it",
        "this",
        "that",
        "today",
        "now",
        "tell",
        "give",
        "do",
        "does",
    }

    def build(
        self,
        user_input,
        memory,
        summary,
        context_manager,
        learning=None,
        user_model=None
    ):

        user_text = (user_input or "").strip()

        normalized = self._normalize(user_text)

        is_casual = self._is_casual(normalized)
        is_learning_request = self._is_learning_request(normalized)

        # ==================================================
        # BASE IDENTITY
        # ==================================================

        prompt = (
            "You are Jarvis, a personal AI assistant.\n"
            "Answer the user's current request directly and stay on topic.\n"
            "Do not introduce unrelated information.\n"
            "Use complete, natural English sentences.\n"
            "Use examples when they are useful, but do not force them.\n"
            "User preferences are soft guidance, not mandatory instructions.\n"
            "Never mention memory, profiles, tracking, or stored user data.\n"
        )

        # ==================================================
        # CASUAL REQUEST
        # ==================================================

        if is_casual:

            prompt += (
                "\nThis is a casual conversation.\n"
                "Respond naturally and briefly.\n"
                "Do not turn the response into a lesson, tutorial, "
                "or unrelated technical explanation.\n"
            )

            prompt += (
                f"\nUser:\n"
                f"{user_text}\n"
                "\nJarvis:"
            )

            return prompt

        # ==================================================
        # CONVERSATION SUMMARY
        # ==================================================

        if summary and self._summary_is_relevant(
            user_text,
            summary
        ):

            prompt += (
                "\nRelevant Conversation Context:\n"
                f"{summary.strip()}\n"
            )

        # ==================================================
        # RELEVANT USER MEMORY
        # ==================================================

        if memory:

            try:

                memory_key = (
                    memory.get(
                        "key",
                        ""
                    )
                    .replace(
                        "_",
                        " "
                    )
                    .strip()
                    .title()
                )

                memory_value = (
                    memory.get(
                        "value",
                        ""
                    )
                )

                if memory_key and memory_value:

                    prompt += (
                        "\nRelevant User Memory:\n"
                        f"- {memory_key}: {memory_value}\n"
                    )

            except AttributeError:
                pass

        # ==================================================
        # CONVERSATION TOPIC
        # ==================================================

        topic = context_manager.get_topic()

        subtopic = context_manager.get_subtopic()

        # Only include stale topic information when it
        # appears relevant to the current request.
        if topic and self._text_related(
            user_text,
            topic
        ):

            prompt += (
                "\nRelevant Current Topic:\n"
                f"{topic}\n"
            )

        if subtopic and self._text_related(
            user_text,
            subtopic
        ):

            prompt += (
                "Relevant Current Subtopic:\n"
                f"{subtopic}\n"
            )

        # ==================================================
        # USER COMMUNICATION PREFERENCES
        # ==================================================

        if user_model:

            communication = user_model.get(
                "communication",
                {}
            )

            if communication:

                tone = communication.get(
                    "tone"
                )

                response_length = communication.get(
                    "response_length"
                )

                feedback_style = communication.get(
                    "feedback_style"
                )

                prompt += (
                    "\nUser Communication Preferences:\n"
                )

                if tone:

                    prompt += (
                        f"- Preferred tone: {tone}\n"
                    )

                if response_length:

                    prompt += (
                        f"- Preferred response length: "
                        f"{response_length}\n"
                    )

                if feedback_style:

                    prompt += (
                        f"- Preferred feedback style: "
                        f"{feedback_style}\n"
                    )

        # ==================================================
        # LEARNING CONTEXT
        # ==================================================

        if learning and is_learning_request:

            subject = learning.get(
                "subject"
            )

            lesson = learning.get(
                "lesson"
            )

            if subject and lesson:

                prompt += (
                    "\nRelevant Learning Context:\n"
                    f"Subject: {subject.title()}\n"
                    f"Current Lesson: {lesson.title()}\n"
                    "Use this context only when it helps answer "
                    "the user's request.\n"
                    "Do not force the conversation into this lesson.\n"
                )

        # ==================================================
        # GENERAL CONVERSATION RULE
        # ==================================================

        if not is_learning_request:

            prompt += (
                "\nThis is a general conversation request.\n"
                "Do not behave like a teacher unless the user "
                "explicitly asks for teaching, explanation, or learning.\n"
            )

        # ==================================================
        # FINAL USER REQUEST
        # ==================================================

        prompt += (
            "\nUser:\n"
            f"{user_text}\n"
            "\nJarvis:"
        )

        return prompt

    # ======================================================
    # NORMALIZATION
    # ======================================================

    def _normalize(
        self,
        text
    ):

        text = text.lower()

        text = re.sub(
            r"[^a-z0-9\s]",
            " ",
            text
        )

        text = re.sub(
            r"\s+",
            " ",
            text
        )

        return text.strip()

    # ======================================================
    # CASUAL DETECTION
    # ======================================================

    def _is_casual(
        self,
        text
    ):

        return text in self.CASUAL_INPUTS

    # ======================================================
    # LEARNING DETECTION
    # ======================================================

    def _is_learning_request(
        self,
        text
    ):

        words = set(
            text.split()
        )

        return bool(
            words.intersection(
                self.LEARNING_KEYWORDS
            )
        )

    # ======================================================
    # TEXT RELATEDNESS
    # ======================================================

    def _text_related(
        self,
        user_text,
        reference_text
    ):

        user_words = self._meaningful_words(
            user_text
        )

        reference_words = self._meaningful_words(
            reference_text
        )

        if not user_words or not reference_words:
            return False

        return bool(
            user_words.intersection(
                reference_words
            )
        )

    # ======================================================
    # SUMMARY RELATEDNESS
    # ======================================================

    def _summary_is_relevant(
        self,
        user_text,
        summary
    ):

        user_words = self._meaningful_words(
            user_text
        )

        if not user_words:
            return False

        # Summary can be structured text containing:
        # Topics / Facts / Pending.
        #
        # We intentionally use word overlap instead of
        # injecting the complete summary for every request.

        summary_words = self._meaningful_words(
            summary
        )

        if not summary_words:
            return False

        # Exact topic overlap.
        if user_words.intersection(
            summary_words
        ):

            return True

        # Strongly learning-related requests can use
        # a learning summary, but only when the summary
        # itself contains learning-related terminology.

        if user_words.intersection(
            self.LEARNING_KEYWORDS
        ) and summary_words.intersection(
            self.LEARNING_KEYWORDS
        ):

            return True

        return False

    # ======================================================
    # REMOVE COMMON WORDS
    # ======================================================

    def _meaningful_words(
        self,
        text
    ):

        normalized = self._normalize(
            text
        )

        return {
            word
            for word in normalized.split()
            if (
                word not in self.STOP_WORDS
                and len(word) > 2
            )
        }