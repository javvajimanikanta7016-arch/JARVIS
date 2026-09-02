import time

from ollama import chat


class LLMClient:

    def __init__(self, model):

        self.model = model

        self.messages = [
            {
                "role": "system",
                "content": (
                    "You are Jarvis, a helpful personal AI assistant. "
                    "Answer the user's current request directly. "
                    "Stay relevant to the current request. "
                    "Keep replies concise unless the user asks for detail."
                ),
            }
        ]

    # ==================================================
    # CLEAN MODEL OUTPUT
    # ==================================================

    @staticmethod
    def _clean_response(text):

        if not text:
            return ""

        text = text.strip()

        # Qwen may place its reasoning before </think>
        # when thinking is disabled at the API level.
        if "</think>" in text:

            text = text.split(
                "</think>",
                1,
            )[1].strip()

        return text

    # ==================================================
    # NORMAL CONVERSATIONAL MODE
    # ==================================================

    def ask(self, prompt):

        self.messages.append(
            {
                "role": "user",
                "content": prompt,
            }
        )

        start = time.perf_counter()

        response = chat(
            model=self.model,
            messages=self.messages,
            think=False,
            keep_alive="15m",
        )

        elapsed = (
            time.perf_counter() - start
        )

        raw_reply = (
            response.message.content or ""
        )

        reply = self._clean_response(
            raw_reply
        )

        print(
            f"LLMClient.ask: {elapsed:.3f}s"
        )

        self.messages.append(
            {
                "role": "assistant",
                "content": reply,
            }
        )

        if len(self.messages) > 20:

            self.messages = [
                self.messages[0],
                *self.messages[-19:],
            ]

        return reply

    # ==================================================
    # SINGLE REQUEST MODE
    # ==================================================

    def ask_once(self, prompt):

        start = time.perf_counter()

        response = chat(
            model=self.model,
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
            think=False,
            keep_alive="15m",
        )

        elapsed = (
            time.perf_counter() - start
        )

        raw_reply = (
            response.message.content or ""
        )

        reply = self._clean_response(
            raw_reply
        )

        print(
            f"LLMClient.ask_once: {elapsed:.3f}s"
        )

        return reply