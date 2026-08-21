class BehaviorTracker:

    def __init__(self):

        self.behaviors = {
            "asks_for_examples": 0,
            "asks_step_by_step": 0,
            "prefers_short_answers": 0,
            "asks_followup_questions": 0
        }

    def observe(self, user_input):

        text = user_input.lower()

        if "example" in text:
            self.behaviors["asks_for_examples"] += 1

        if "step by step" in text:
            self.behaviors["asks_step_by_step"] += 1

        if "short" in text:
            self.behaviors["prefers_short_answers"] += 1

        if any(
            word in text
            for word in [
                "why",
                "how",
                "what",
                "when",
                "where"
            ]
        ):
            self.behaviors["asks_followup_questions"] += 1

        print("\nBEHAVIORS:")
        print(self.behaviors)

        return self.behaviors

    def get(self):

        return self.behaviors.copy()