"""Manual diagnostic; not run during automated test collection."""

if __name__ == "__main__":
    from brain.user_model.behavior_tracker import BehaviorTracker
    from brain.user_model.communication_profile import CommunicationProfile


    tracker = BehaviorTracker()
    communication = CommunicationProfile()


    tracker.observe("Can you explain this step by step?")
    tracker.observe("Can you give me an example?")
    tracker.observe("Give me another example.")
    tracker.observe("Why does this work?")
    tracker.observe("How does this work?")
    tracker.observe("What does this mean?")


    behaviors = tracker.get()

    communication.learn_from_behavior(behaviors)


    print("\nBEHAVIORS:")
    print(behaviors)

    print("\nCOMMUNICATION PROFILE:")
    print(communication.get())
