class DependencyBuilder:

    def build(self, tasks):

        if not tasks:
            return tasks

        for i in range(len(tasks)):

            if i == 0:
                tasks[i].depends_on = []

            else:
                tasks[i].depends_on = [tasks[i - 1].id]

        return tasks