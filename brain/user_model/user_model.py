from brain.user_model.identity_profile import IdentityProfile
from brain.user_model.goal_profile import GoalProfile
from brain.user_model.interest_profile import InterestProfile
from brain.user_model.learning_profile import LearningProfile
from brain.user_model.communication_profile import CommunicationProfile
from brain.user_model.behavior_profile import BehaviorProfile
from brain.user_model.growth_profile import GrowthProfile


class UserModel:

    def __init__(self):

        self.identity = IdentityProfile()

        self.goals = GoalProfile()

        self.interests = InterestProfile()

        self.learning = LearningProfile()

        self.communication = CommunicationProfile()

        self.behavior = BehaviorProfile()

        self.growth = GrowthProfile()

    # -------------------------
    # Convert model → dictionary
    # -------------------------

    def get(self):

        return {

            "identity":
                self.identity.get(),

            "goals":
                self.goals.get(),

            "interests":
                self.interests.get(),

            "learning":
                self.learning.get(),

            "communication":
                self.communication.get(),

            "behavior":
                self.behavior.get(),

            "growth":
                self.growth.get()
        }

    # -------------------------
    # Restore dictionary → model
    # -------------------------

    def load(
        self,
        data
    ):

        profiles = {

            "identity":
                self.identity,

            "goals":
                self.goals,

            "interests":
                self.interests,

            "learning":
                self.learning,

            "communication":
                self.communication,

            "behavior":
                self.behavior,

            "growth":
                self.growth
        }

        for profile_name, values in data.items():

            profile = profiles.get(
                profile_name
            )

            if not profile:
                continue

            if not isinstance(
                values,
                dict
            ):
                continue

            for key, value in values.items():

                profile.update(
                    key,
                    value
                )