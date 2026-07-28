class ReasoningEngine:

    def reason(self, capability, workflow, command):

        decision = self.make_decision(
            capability,
            command
        )

        reason = {
            "goal": f"{command['action']} {command['target']}",
            "capability": capability,
            "workflow": workflow,
            "decision": decision
        }

        return reason

    def make_decision(
        self,
        capability,
        command
    ):

        action = command["action"]
        target = command["target"]

        if not target.strip():

            return "Ask user for clarification."

        if capability == "automation":

            return "Execute automation workflow."

        if capability == "search":

            return "Execute search workflow."

        if capability == "learning":

            return "Start teaching workflow."

        if capability == "conversation":

            return "Respond conversationally."

        return "Proceed with execution."

    def display(self, reason):

        print("\n━━━━━━━━━━━━━━━━━━━━━━")
        print("🧩 JARVIS REASONING")
        print("━━━━━━━━━━━━━━━━━━━━━━")

        print(f"Goal       : {reason['goal']}")
        print(f"Capability : {reason['capability']}")
        print(f"Workflow   : {reason['workflow']}")
        print(f"Decision   : {reason['decision']}")

        print("━━━━━━━━━━━━━━━━━━━━━━\n")

    def should_execute(self, reason):
        return reason["decision"] != "Ask user for clarification."