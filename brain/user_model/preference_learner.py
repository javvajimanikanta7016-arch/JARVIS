class PreferenceLearner:

    def learn(self, behaviors):

        preferences = {}

        # -----------------
        # Learning
        # -----------------

        learning = {}

        if behaviors["asks_for_examples"] >= 3:
            learning["favorite_examples"] = True

        if behaviors["asks_step_by_step"] >= 3:
            learning["learning_style"] = "step_by_step"

        if learning:
            preferences["learning"] = learning

        # -----------------
        # Communication
        # -----------------

        communication = {}

        if behaviors["prefers_short_answers"] >= 3:
            communication["response_length"] = "short"

        if communication:
            preferences["communication"] = communication

        # -----------------
        # Behavior
        # -----------------

        behavior = {}

        if behaviors["asks_followup_questions"] >= 3:
            behavior["curiosity_level"] = "high"

        if behavior:
            preferences["behavior"] = behavior

        return preferences