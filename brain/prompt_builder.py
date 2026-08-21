class PromptBuilder:

    def build(
        self,
        user_input,
        memory,
        summary,
        context_manager,
        learning=None,
        user_model=None
    ):

        prompt = (
            "You are Jarvis, a personal AI assistant.\n"
            "Answer in complete, natural English sentences.\n"
            "Do not answer with only one word unless the user explicitly asks for it.\n"
            "If relevant user preferences are available, adapt your response naturally.\n"
            "Never mention memory, profiles, tracking, or stored user data.\n\n"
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

        # -------------------------
        # User Preferences
        # -------------------------

        if user_model:

            communication = user_model.get(
                "communication",
                {}
            )

            if communication:

                tone = communication.get("tone")
                response_length = communication.get(
                    "response_length"
                )
                feedback_style = communication.get(
                    "feedback_style"
                )

                prompt += "User Communication Preferences:\n"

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

                prompt += "\n"

        # -------------------------
        # Learning Session
        # -------------------------

        if learning:

            prompt += (
                "Learning Session:\n"
                f"Subject: {learning['subject'].title()}\n"
                f"Current Lesson: {learning['lesson'].title()}\n\n"
                "You are acting as a professional teacher.\n"
                "Teach ONLY the current lesson.\n"
                "Do not move to future lessons unless the user asks.\n\n"
            )

        # -------------------------
        # User Request
        # -------------------------

        prompt += (
            f"User: {user_input}\n"
            "Jarvis:"
        )

        return prompt