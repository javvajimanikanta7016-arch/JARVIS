from brain.goal import Goal


class GoalReasoner:

    def reason(self, user_input):

        text = user_input.lower()

        if any(word in text for word in [
            "learn",
            "teach",
            "study",
            "practice",
            "interview"
        ]):

            return Goal(
                "learning",
                user_input
            )

        if any(word in text for word in [
            "plan",
            "schedule"
        ]):

            return Goal(
                "planning",
                user_input
            )

        if any(word in text for word in [
            "search",
            "find",
            "research"
        ]):

            return Goal(
                "research",
                user_input
            )

        if any(word in text for word in [
            "open",
            "launch",
            "start"
        ]):

            return Goal(
                "automation",
                user_input
            )

        return Goal(
            "conversation",
            user_input
        )