from automation.router import Router


class Brain:

    def __init__(self, router, executor):

        self.router = router
        self.executor = executor

    def think(self, capability, command, planner):

        # Fast Path
        if capability == "conversation":
            return self.router.handle(command)

        if capability == "memory":
            return self.router.handle(command)

        if capability == "notes":
            return self.router.handle(command)

        # Agent Path
        plan = planner.create_plan(command)

        return self.executor.execute(plan)