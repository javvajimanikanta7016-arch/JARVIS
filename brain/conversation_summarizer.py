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
Summarize this conversation.

Keep only important facts.

Include:

- Topics discussed
- User goals
- Important conclusions

Ignore greetings and small talk.

Conversation:

{history}
"""

        return self.llm.ask_once(prompt)