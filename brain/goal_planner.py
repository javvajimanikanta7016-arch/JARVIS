from brain.task import Task


class GoalPlanner:

    def create_plan(self, command):

        # Default plan
        plan = [
            Task(
                1,
                command["action"],
                command["target"]
            )
        ]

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

                Task(
                    1,
                    "open",
                    first.strip()
                ),

                Task(
                    2,
                    "search",
                    second.strip(),
                    depends_on=[1]
                )

            ]

        return plan