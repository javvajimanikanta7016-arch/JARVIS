class ReasoningEngine:

    def reason(self, capability, workflow, command):

        reason = {
            "goal": f"{command['action']} {command['target']}",
            "capability": capability,
            "workflow": workflow,
            "decision": "Proceed with execution."
        }

        return reason

    def display(self, reason):

        print("\n━━━━━━━━━━━━━━━━━━━━━━")
        print("🧩 JARVIS REASONING")
        print("━━━━━━━━━━━━━━━━━━━━━━")

        print(f"Goal       : {reason['goal']}")
        print(f"Capability : {reason['capability']}")
        print(f"Workflow   : {reason['workflow']}")
        print(f"Decision   : {reason['decision']}")

        print("━━━━━━━━━━━━━━━━━━━━━━\n")