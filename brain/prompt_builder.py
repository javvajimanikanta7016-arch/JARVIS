class PromptBuilder:

    def build(
        self,
        user_input,
        memory,
        summary,
        context_manager,
        learning=None,
        is_learning_request=False
    ):

        prompt = (
            "You are Jarvis, a personal AI assistant.\n"
            "Answer in complete, natural English sentences.\n"
            "Do not answer with only word unless the user explicitly asks for it.\n"
            "If relevant user memory is available, use it naturally.\n"
            "Never mention memory or stored data.\n\n"
        )

        # -------------------------
        # Conversation Summary
        # -------------------------

        if summary:

           prompt += (
              "Conversation Summary:\n"
               f"{summary}\n\n"
           )

        # -------------------------
        # User Memory
        # -------------------------

        if memory:

            prompt += (
                "Relevant User Memory:\n"
                f"- {memory['key'].replace('_', ' ').title()}: "
                f"{memory['value']}\n\n"
            )

        # -------------------------
        # Conversation Context
        # -------------------------

        topic = context_manager.get_topic()

        if topic:

            prompt += (
                f"Current Topic: {topic}\n"
            )

        subtopic = context_manager.get_subtopic()

        if subtopic:

            prompt += (
                f"Current Subtopic: {subtopic}\n"
            )

        prompt += "\n"

        if learning and is_learning_request:

           prompt += (
                "Learning Session:\n"
                f"Subject: {learning['subject'].title()}\n"
                f"Current Lesson: {learning['lesson'].title()}\n\n"

               "You are acting as a professional teacher.\n"
               "Teach ONLY the current lesson.\n"
               "Do not move to future lessons unless the user asks.\n\n"
           )

        prompt += "\n"

        prompt += (
           f"User: {user_input}\n"
           "Jarvis:"
        )

        return prompt