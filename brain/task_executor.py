from brain.retry_manager import RetryManager
from brain.event_logger import EventLogger
from brain.failure_analyzer import FailureAnalyzer
from brain.reflection_engine import ReflectionEngine
from brain.reflection_memory import ReflectionMemory

class TaskExecutor:

    def __init__(self, router):

        self.router = router
        self.reflection = ReflectionEngine()
        self.reflection_memory = ReflectionMemory()
        self.retry_manager = RetryManager(
            router
        )
        self.logger = EventLogger()
        self.failure_analyzer = FailureAnalyzer()

    def execute(self, plan):

        for task in plan:

            task.status = "running"

            self.logger.log(f"Executing Task {task.id}: {task.action} {task.target}")

            result = self.router.handle(
                task.to_command()
            )

            if result:
                task.status = "completed"
                task.result = result

                self.logger.log(
                    f"Task {task.id} completed."
                )

                reflection = self.reflection.reflect(
                    task,
                    True
                )

                self.reflection.display(
                reflection
                )

                self.reflection_memory.add(
                    reflection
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

            reflection = self.reflection.reflect(
                task,
                False                
            )

            self.reflection.display(
            reflection
            )

            self.reflection_memory.add(
            reflection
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