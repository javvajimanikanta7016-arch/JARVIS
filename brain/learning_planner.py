from brain.roadmaps import ROADMAPS
from utils.local_store import LocalStore


class LearningPlanner:
    def __init__(self):
        self.file = "memory/learning_progress.json"
        self.store = LocalStore(self.file)
        self.store.initialize({})

    def load(self):
        return self.store.read()

    def save(self, data):
        self.store.write(data)

    def start_learning(self, subject):
        subject = subject.lower()
        if subject not in ROADMAPS:
            return False

        def start(data):
            if subject not in data:
                data[subject] = {"completed": [], "current": ROADMAPS[subject][0]}
        self.store.update(start)
        return True

    def current_topic(self, subject):

        subject = subject.lower()

        data = self.load()

        if subject not in data:
           return None

        return data[subject]["current"]

    def complete_current(self, subject):
        subject = subject.lower()

        def complete(data):
            if subject not in data:
                return False
            progress = data[subject]
            current = progress["current"]
            if current is None:
                return False
            if current not in progress["completed"]:
                progress["completed"].append(current)
                roadmap = ROADMAPS[subject]
                index = roadmap.index(current)
                progress["current"] = roadmap[index + 1] if index + 1 < len(roadmap) else None
            return True

        return self.store.update(complete)

    def progress(self, subject):

        subject = subject.lower()

        data = self.load()

        if subject not in data:
            return None

        completed = len(data[subject]["completed"])
        total = len(ROADMAPS[subject])
        remaining = total - completed

        percentage = round((completed / total) * 100)

        return {
          "completed": completed,
          "remaining": remaining,
          "total": total,
          "percentage": percentage
        }

    def is_completed(self, subject):

        subject = subject.lower()

        data = self.load()

        if subject not in data:
            return False

        return data[subject]["current"] is None

    def completed_topics(self, subject):

        subject = subject.lower()

        data = self.load()

        if subject not in data:
            return []

        return data[subject]["completed"]

    def reset(self, subject):
        subject = subject.lower()

        def reset_progress(data):
            if subject in data:
                data[subject] = {"completed": [], "current": ROADMAPS[subject][0]}
        self.store.update(reset_progress)
