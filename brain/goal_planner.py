class GoalPlanner:

    def create_plan(self, command):

        # Default
        plan = [command]

        # Multi-step rule
        if (
            command["action"] == "open"
            and " and search " in command["target"]
        ):

            first, second = command["target"].split(
                " and search ",
                1
            )

            plan = [

                {
                    "action": "open",
                    "target": first.strip()
                },

                {
                    "action": "search",
                    "target": second.strip()
                }

            ]

        return plan