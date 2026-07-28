class WorkflowSelector:

    def select(self, capability):

        workflows = {

            "automation": "automation_workflow",

            "search": "search_workflow",

            "learning": "teaching_workflow",

            "conversation": "conversation_workflow",

            "memory": "memory_workflow",

            "note": "note_workflow"

        }

        return workflows.get(
            capability,
            "default_workflow"
        )