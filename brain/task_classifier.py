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

    def classify(self, tasks):

        for task in tasks:

            task.type = self.TYPES.get(

                task.action,

                "general"

            )

        return tasks