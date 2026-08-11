class LessonGenerator:

    def __init__(self, llm):
        self.llm = llm

    def generate(self, topic):

        prompt = f"""
You are an expert programming teacher.

Teach the topic:

{topic}

Use this exact format.

# Definition

# Why it matters

# Syntax

# Example

# Common mistakes

# Mini exercise

Assume the student is a complete beginner.
"""

        return self.llm.ask_once(prompt)