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