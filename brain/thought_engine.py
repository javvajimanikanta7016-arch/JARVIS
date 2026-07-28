class ThoughtEngine:

    def think(
        self,
        command,
        capability,
        workflow
    ):

        thought = {

            "goal": f"{command['action']} {command['target']}",

            "capability": capability,

            "workflow": workflow,

            "strategy": self.choose_strategy(capability)

        }

        return thought

    def display(self, thought):

        print("\n━━━━━━━━━━━━━━━━━━━━━━")
        print("🧠 JARVIS THOUGHT")
        print("━━━━━━━━━━━━━━━━━━━━━━")

        print(f"Goal       : {thought['goal']}")
        print(f"Capability : {thought['capability']}")
        print(f"Workflow   : {thought['workflow']}")
        print(f"Strategy   : {thought['strategy']}")

        print("━━━━━━━━━━━━━━━━━━━━━━\n")

    def choose_strategy(self, capability):

        strategies = {

            "automation": "execute",

            "search": "research",

            "learning": "teach",

            "conversation": "discuss",

            "memory": "remember",

            "note": "record"

        }

        return strategies.get(
            capability,
            "default"
        )