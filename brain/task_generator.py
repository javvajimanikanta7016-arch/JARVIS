from brain.task import Task
from brain.sentence_splitter import SentenceSplitter
from brain.dependency_builder import DependencyBuilder
from brain.task_classifier import TaskClassifier

class TaskGenerator:

    def __init__(self):

        self.splitter = SentenceSplitter()

        self.dependencies = DependencyBuilder()

        self.classifier = TaskClassifier()

    def generate(self, command):

        parts = self.splitter.split(
            f"{command['action']} {command['target']}"
        )

        tasks = []

        for i, part in enumerate(parts, start=1):

            words = part.split()

            action = words[0]

            target = " ".join(words[1:])

            task = Task(
                i,
                action,
                target
            )

            tasks.append(task)

        tasks = self.classifier.classify(tasks)
 
        tasks = self.dependencies.build(tasks)

        return tasks