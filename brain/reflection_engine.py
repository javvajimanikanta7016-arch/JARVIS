class ReflectionEngine:

    def reflect(self, task, success):

        if success:

            result = "Task completed successfully."

        else:

            result = "Task execution failed."

        reflection = {
            "task": f"{task.action} {task.target}",
            "result": result
        }

        return reflection

    def display(self, reflection):

        print("\n━━━━━━━━━━━━━━━━━━━━━━")
        print("🔍 JARVIS REFLECTION")
        print("━━━━━━━━━━━━━━━━━━━━━━")

        print(f"Task   : {reflection['task']}")
        print(f"Result : {reflection['result']}")

        print("━━━━━━━━━━━━━━━━━━━━━━\n")