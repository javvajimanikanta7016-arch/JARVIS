class PreferenceLearner:

    def learn(self, behaviors):

        preferences = {}

        communication = {}

        # -------------------------
        # Examples
        # -------------------------

        if behaviors["asks_for_examples"] >= 2:

            communication["feedback_style"] = "use_examples"

        # -------------------------
        # Step-by-step
        # -------------------------

        if behaviors["asks_step_by_step"] >= 2:

            communication["tone"] = "step_by_step"

        # -------------------------
        # Short answers
        # -------------------------

        if behaviors["prefers_short_answers"] >= 2:

            communication["response_length"] = "short"

        # -------------------------
        # Return preferences
        # -------------------------

        if communication:

            preferences["communication"] = communication

        return preferences