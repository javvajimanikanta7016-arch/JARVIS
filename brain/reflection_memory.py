class ReflectionMemory:

    def __init__(self):

        self.history = []

    def add(self, reflection):

        self.history.append(reflection)

    def recent(self, limit=10):

        return self.history[-limit:]