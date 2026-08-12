class TaskClassifier:

    TYPES = {
        "open": "automation",
        "search": "search",

        "teach": "learning",
        "learn": "learning",
        "learning": "learning",

        "remember": "memory",
        "note": "note",
        "save": "note",
    }

    def __init__(self, session_manager=None, learning_manager=None):

        self.session_manager = session_manager
        self.learning_manager = learning_manager

    def classify(self, tasks):

        for task in tasks:

            # ---------------------------------
            # Active quiz has highest priority
            # ---------------------------------

            if (
                self.learning_manager is not None
                and self.learning_manager.is_waiting_for_answer()
            ):

                task.type = "learning"

                continue

            # ---------------------------------
            # Normal classification
            # ---------------------------------

            task.type = self.TYPES.get(
                task.action,
                "general"
            )

        return tasks