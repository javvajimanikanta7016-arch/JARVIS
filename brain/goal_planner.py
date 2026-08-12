from brain.task_generator import TaskGenerator


class GoalPlanner:

    def __init__(self, learning_manager=None):

        self.generator = TaskGenerator(
            learning_manager=learning_manager
        )

    def create_plan(self, command):

        return self.generator.generate(command)