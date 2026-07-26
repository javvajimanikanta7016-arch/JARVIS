class TaskExecutor:

    def __init__(self, router):

        self.router = router

    def execute(self, plan):

        for task in plan:

            if self.router.handle(task.to_command()):

                task.status = "completed"

            else:

                task.status = "failed"

                break

        return plan