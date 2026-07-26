from brain.task_generator import TaskGenerator


class GoalPlanner:

    def __init__(self):

        self.generator = TaskGenerator()

    def create_plan(self, command):

        return self.generator.generate(command)