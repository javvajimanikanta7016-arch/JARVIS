from urllib import response

from ollama import chat


class LLMClient:
    def __init__(self, model):
        self.model = model

        self.messages = [
            {
                "role": "system",
                "content": (
                    "You are Jarvis, a helpful AI assistant. "
                    "Keep your replies short unless the user asks for details."
                ),
            }
        ]

    def ask(self, prompt):
        self.messages.append(
            {
                "role": "user",
                "content": prompt,
            }
        )

        response = chat(
            model=self.model,
            messages=self.messages,
        )

        reply = response.message.content

        self.messages.append(
            {
                "role": "assistant",
                "content": reply,
            }
        )

        # Keep only recent history
        if len(self.messages) > 20:
            self.messages = [
                self.messages[0],
                *self.messages[-19:]
            ]

        return reply

    def ask_once(self, prompt):
        response = chat(
            model=self.model,
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
        )

        return response.message.content   