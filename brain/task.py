class Task:

    def __init__(
        self,
        task_id,
        action,
        target,
        depends_on=None
    ):

        self.id = task_id

        self.action = action

        self.target = target

        self.status = "pending"

        self.type = "general"

        self.depends_on = depends_on or []

        self.result = None

    def to_command(self):

        return {
            "action": self.action,
            "target": self.target
        }