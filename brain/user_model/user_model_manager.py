from brain.user_model.user_model import UserModel
from brain.user_model.user_model_storage import UserModelStorage


class UserModelManager:

    def __init__(
        self,
        storage=None
    ):

        self.user = UserModel()

        self.storage = storage or UserModelStorage()

        self.load()

    # -------------------------
    # Save
    # -------------------------

    def save(self):

        data = self.user.get()

        self.storage.save(data)

    # -------------------------
    # Load
    # -------------------------

    def load(self):

        data = self.storage.load()

        if not data:
            return False

        self.user.load(data)

        return True

    # -------------------------
    # Generic profile update
    # -------------------------

    def update_profile(
        self,
        profile,
        key,
        value
    ):

        if not hasattr(
            self.user,
            profile
        ):
            return False

        selected_profile = getattr(
            self.user,
            profile
        )

        selected_profile.update(
            key,
            value
        )

        self.save()

        return True

    # -------------------------
    # Get profile
    # -------------------------

    def get_profile(
        self,
        profile
    ):

        if not hasattr(
            self.user,
            profile
        ):
            return None

        selected_profile = getattr(
            self.user,
            profile
        )

        return selected_profile.get()

    # -------------------------
    # Get everything
    # -------------------------

    def get_all(self):

        return self.user.get()

    # -------------------------
    # Update preferences
    # -------------------------

    def update_preferences(
        self,
        preferences
    ):

        for profile, values in preferences.items():

            if not hasattr(
                self.user,
                profile
            ):
                continue

            selected_profile = getattr(
                self.user,
                profile
            )

            for key, value in values.items():

                selected_profile.update(
                    key,
                    value
                )

        self.save()

        return True

    # -------------------------
    # Observe goals
    # -------------------------

    def observe_goal(
        self,
        text
    ):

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

                    self.save()

                    return {
                        "type": "goal_added",
                        "goal": goal
                    }

                return {
                    "type": "goal_exists",
                    "goal": goal
                }

        return None