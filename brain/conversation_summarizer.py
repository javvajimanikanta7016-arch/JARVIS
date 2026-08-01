class ConversationSummarizer:

    def __init__(self, llm):
        self.llm = llm

    def summarize(self, conversation):

        history = ""

        for message in conversation:
            history += (
                f"{message['role']}: "
                f"{message['text']}\n"
            )

        prompt = f"""
You are summarizing a conversation for long-term memory.

Write ONLY factual information.

Rules:

- Do NOT guess.
- Do NOT infer user goals.
- Do NOT infer personality.
- Do NOT infer preferences.
- Do NOT speculate.
- Ignore greetings.
- Ignore "exit", "bye", and similar messages.
- Ignore temporary actions.
- Include only information that will still be useful in future conversations.

Output exactly this format:

Topics:
- ...

Facts:
- ...

Pending:
- ...

Conversation:

{history}
"""

        return self.llm.ask_once(prompt)