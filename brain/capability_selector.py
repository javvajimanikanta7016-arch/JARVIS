class CapabilitySelector:

    def select(self, command):

        action = command["action"]

        if action == "open":

            return "automation"

        if action == "search":

            return "search"

        if action == "learning":

            return "learning"

        if action == "remember":

            return "memory"

        return "conversation"