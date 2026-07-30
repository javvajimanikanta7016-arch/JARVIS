from brain.user_model.user_model import UserModel


class UserModelManager:

    def __init__(self):

        self.user = UserModel()

    def update_profile(
        self,
        profile,
        key,
        value
    ):

        if hasattr(self.user, profile):

            selected_profile = getattr(
                self.user,
                profile
            )

            selected_profile.update(
                key,
                value
            )

    def get_profile(
        self,
        profile
    ):

        if hasattr(
            self.user,
            profile
        ):

            return getattr(
                self.user,
                profile
            ).get()

    def observe_goal(self, text):

        text = text.lower()

        keywords = [

            "i want to",
            "my goal is",
            "i want",
            "my dream is"

        ]

        for keyword in keywords:

            if keyword in text:

                goal = text.replace(
                    keyword,
                    ""
                ).strip()

                goals = self.user.goals.long_term

                if goal not in goals:

                    goals.append(goal)

                    return {

                        "type": "goal_added",

                        "goal": goal

                    }

                return {

                    "type": "goal_exists",

                    "goal": goal

                }

    def update_preferences(self, preferences):

        for key, value in preferences.items():

            self.user.preferences.update(
                key,
                value
            )

    def update_preferences(self, preferences):

        for profile, values in preferences.items():

            if hasattr(self.user, profile):

                selected_profile = getattr(
                    self.user,
                    profile
                )

                for key, value in values.items():

                        selected_profile.update(
                            key,
                            value
                        ) 

        return None

    

