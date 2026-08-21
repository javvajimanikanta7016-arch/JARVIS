class ProfileUpdater:

    def __init__(
        self,
        behavior_tracker,
        user_model_manager,
        preference_learner
    ):

        self.behavior_tracker = behavior_tracker
        self.user_model_manager = user_model_manager
        self.preference_learner = preference_learner

    def update(self):

        behaviors = self.behavior_tracker.get()

        preferences = self.preference_learner.learn(
            behaviors
        )

        if preferences:

            self.user_model_manager.update_preferences(
                preferences
            )

        return preferences