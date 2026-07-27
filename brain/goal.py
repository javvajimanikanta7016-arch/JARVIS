class Goal:

    def __init__(self, category, description):

        self.category = category
        self.description = description

    def __repr__(self):

        return f"Goal({self.category}, {self.description})"