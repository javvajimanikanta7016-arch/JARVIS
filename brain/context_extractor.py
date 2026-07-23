import json


class ContextExtractor:

    def __init__(self, llm):
        self.llm = llm

    def _build_prompt(self, user_input,current_topic,
                      current_subtopic,recent_contexts):

        return f"""
You are a context extraction engine for an AI assistant.

Your task is to analyze the user's message.

Determine whether the message contains conversational context.

If the message introduces a new main topic,
extract the topic.

If it introduces only a subtopic,
extract only the subtopic.

If the message is an app command,
search command,
automation command,
or website command,
do not extract context.

Return ONLY valid JSON.

Schema:

{{
    "has_context": true,
    "topic": null,
    "subtopic": null
}}

Never explain.
Never use markdown.
Never write anything except JSON.

Current Topic:

{current_topic}

Current Subtopic:

{current_subtopic}

Recent Contexts:

{recent_contexts}

User Message:

{user_input}
"""

    def extract(self, user_input,context_manager):

        prompt = self._build_prompt(
            user_input,
            context_manager.get_topic(),
            context_manager.get_subtopic(),
            context_manager.get_recent()
        )
        response = self.llm.ask_once(prompt)
        return json.loads(response)