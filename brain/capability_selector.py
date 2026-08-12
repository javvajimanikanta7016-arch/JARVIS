class CapabilitySelector:

    def __init__(self, learning_manager=None):

        self.learning_manager = learning_manager

    def select(self, command):

        action = command["action"]

        # ---------------------------------
        # Active quiz answer
        # ---------------------------------

        if self.learning_manager:

            if self.learning_manager.is_waiting_for_answer():

                return "learning"

        # ---------------------------------
        # Normal capabilities
        # ---------------------------------

        if action == "open":

            return "automation"

        if action == "search":

            return "search"

        if action == "learning":

            return "learning"

        if action == "remember":

            return "memory"

        if action == "note":

            return "note"

        return "conversation"