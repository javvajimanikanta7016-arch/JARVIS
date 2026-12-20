"""Manual diagnostic; not run during automated test collection."""

if __name__ == "__main__":
    from brain.user_model.behavior_tracker import BehaviorTracker
    from brain.user_model.preference_learner import PreferenceLearner
    from brain.user_model.user_model_manager import UserModelManager
    from brain.user_model.profile_updater import ProfileUpdater


    behavior_tracker = BehaviorTracker()

    preference_learner = PreferenceLearner()

    user_model_manager = UserModelManager()

    updater = ProfileUpdater(
        behavior_tracker,
        user_model_manager,
        preference_learner
    )


    # Simulate user behavior

    behavior_tracker.observe(
        "Can you give me an example?"
    )

    behavior_tracker.observe(
        "Can you give me another example?"
    )

    behavior_tracker.observe(
        "Explain it step by step"
    )


    # Update profile

    updater.update()


    print("\nCOMMUNICATION PROFILE:")

    print(
        user_model_manager.get_profile(
            "communication"
        )
    )
