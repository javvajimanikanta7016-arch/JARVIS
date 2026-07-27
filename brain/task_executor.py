from brain.retry_manager import RetryManager
from brain.event_logger import EventLogger
from brain.failure_analyzer import FailureAnalyzer

class TaskExecutor:

    def __init__(self, router):

        self.router = router
        self.retry_manager = RetryManager(
            router
        )
        self.logger = EventLogger()
        self.failure_analyzer = FailureAnalyzer()

    def execute(self, plan):

        for task in plan:

            task.status = "running"

            self.logger.log(f"Executing Task {task.id}: {task.action} {task.target}")

            success = self.router.handle(
                task.to_command()
            )

            if success:

                task.status = "completed"

                self.logger.log(
                    f"Task {task.id} completed."
                )

                continue



            decision = self.failure_analyzer.analyze(task)

            if decision == "retry":

                retry = self.retry_manager.retry(task)

                if retry:

                    task.status = "completed"

                    self.logger.log(
                        f"Task {task.id} recovered."
                    )

                    continue

            task.status = "failed"

            self.logger.log(
                f"Task {task.id} failed."
            )

            self.skip_dependents(
                task,
                plan
            )

            break

        return plan

    def skip_dependents(self, failed_task, plan):

        for task in plan:

            if failed_task.id in task.depends_on:

                task.status = "skipped"