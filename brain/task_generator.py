from brain.task import Task
from brain.sentence_splitter import SentenceSplitter


class TaskGenerator:

    def __init__(self):

        self.splitter = SentenceSplitter()

    def generate(self, command):

        parts = self.splitter.split(
            f"{command['action']} {command['target']}"
        )

        tasks = []

        previous = None

        for i, part in enumerate(parts, start=1):

            words = part.split()

            action = words[0]

            target = " ".join(words[1:])

            depends = []

            if previous is not None:
                depends = [previous]

            task = Task(
                i,
                action,
                target,
                depends
            )

            tasks.append(task)

            previous = i


        return tasks