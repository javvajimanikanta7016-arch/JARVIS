import json
import os

from brain.roadmaps import ROADMAPS


class LearningPlanner:

    def __init__(self):

        self.file = "memory/learning_progress.json"

        if not os.path.exists(self.file):

            with open(self.file, "w") as f:
                json.dump({}, f, indent=4)

    def load(self):

        with open(self.file,"r")as f:
            return json.load(f)

    def save(self, data):

        with open(self.file, "w") as f:
            json.dump(data, f, indent=4)

    def start_learning(self, subject):

       subject = subject.lower()

       if subject not in ROADMAPS:
          return False

       data = self.load()

       if subject not in data:

          data[subject] = {

            "completed": [],

            "current": ROADMAPS[subject][0]

          }

          self.save(data)

       return True

    def current_topic(self, subject):

        subject = subject.lower()

        data = self.load()

        if subject not in data:
           return None

        return data[subject]["current"]

    def complete_current(self, subject):
        subject = subject.lower()

        data = self.load()

        if subject not in data:
            return False

        progress = data[subject]

        current = progress["current"]

        if current not in progress["completed"]:
            progress["completed"].append(current)

            roadmap = ROADMAPS[subject]

            index = roadmap.index(current)

            if index + 1 < len(roadmap):
             progress["current"] = roadmap[index + 1]

        data[subject] = progress
        self.save(data)

        return True

    def next_topic(self, subject):

        subject = subject.lower()

        data = self.load()

        if subject not in data:
            return None

        progress = data[subject]

        roadmap = ROADMAPS[subject]

        current = progress["current"]

        if current not in roadmap:
         return None

        index = roadmap.index(current)

        if index + 1 >= len(roadmap):
         return None

        progress["current"] = roadmap[index + 1]

        data[subject] = progress
        self.save(data)

        return progress["current"]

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