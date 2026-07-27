from brain.event_logger import EventLogger


class RetryManager:

    def __init__(self, router):

        self.router = router
        self.logger = EventLogger()

    def retry(self, task):

        self.logger.log(
            f"Retrying Task {task.id}..."
        )

        success = self.router.handle(
            task.to_command()
        )

        return success