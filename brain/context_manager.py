from collections import deque


class ContextManager:

    def __init__(self, max_contexts=5):

        self.topic = None
        self.subtopic = None

        self.recent_contexts = deque(maxlen=max_contexts)

    def start_new_topic(self, topic):

       self.topic = topic
       self.subtopic = None

       self.recent_contexts.append(topic)

    def set_subtopic(self, subtopic):

        self.subtopic = subtopic
        self.recent_contexts.append(subtopic)

    def get_topic(self):

        return self.topic

    def get_subtopic(self):

        return self.subtopic

    def get_recent(self):

        return list(self.recent_contexts)

    def clear(self):

        self.topic = None
        self.subtopic = None
        self.recent_contexts.clear()