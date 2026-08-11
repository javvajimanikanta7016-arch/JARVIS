from brain.roadmaps import ROADMAPS

class KnowledgeGraph:

    def __init__(self):

        self.graph = {}

        self.build()

    def add_topic(self, topic):

        if topic not in self.graph:

            self.graph[topic] = {
                "parents": [],
                "children": []
            }

    def connect(self, parent, child):

        self.add_topic(parent)
        self.add_topic(child)

        if child not in self.graph[parent]["children"]:

            self.graph[parent]["children"].append(child)

        if parent not in self.graph[child]["parents"]:

            self.graph[child]["parents"].append(parent)

    def build(self):

        for subject, roadmap in ROADMAPS.items():

            for topic in roadmap:

                self.add_topic(topic)

            for i in range(len(roadmap) - 1):

                self.connect(
                    roadmap[i],
                    roadmap[i + 1]
                )

    def next_topics(self, topic):

        if topic not in self.graph:
            return []

        return self.graph[topic]["children"]

    def previous_topics(self, topic):

        if topic not in self.graph:
            return []

        return self.graph[topic]["parents"]