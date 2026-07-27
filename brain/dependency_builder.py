class DependencyBuilder:

    def build(self, tasks):

        if not tasks:
            return tasks

        # First task never depends on anything
        tasks[0].depends_on = []

        for i in range(1, len(tasks)):

            current = tasks[i]
            previous = tasks[i - 1]

            # Default
            current.depends_on = []

            # Learning depends on searching
            if (
                previous.type == "search"
                and current.type == "learning"
            ):
                current.depends_on = [previous.id]

            # Search depends on opening an application
            elif (
                previous.type == "automation"
                and current.type == "search"
            ):
                current.depends_on = [previous.id]

        return tasks