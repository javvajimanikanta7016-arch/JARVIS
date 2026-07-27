class FailureAnalyzer:

    def analyze(self, task):

        if task.type == "automation":

            return "retry"

        if task.type == "search":

            return "retry"

        if task.type == "learning":

            return "fallback"

        return "stop"