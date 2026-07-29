class ReflectionEngine:

    def reflect(self, task, success):

        if success:

            result = "Task completed successfully."
            observation = "Execution finished without errors."
            improvement = "No improvement required."

        else:

            result = "Task execution failed."
            observation = "Execution could not be completed."
            improvement = "Review the command or workflow."

        reflection = {

            "task": f"{task.action} {task.target}",

            "result": result,

            "observation": observation,

            "improvement": improvement

        }

        return reflection

    def display(self, reflection):

        print("\n━━━━━━━━━━━━━━━━━━━━━━")
        print("🔍 JARVIS REFLECTION")
        print("━━━━━━━━━━━━━━━━━━━━━━")

        print(f"Task         : {reflection['task']}")
        print(f"Result       : {reflection['result']}")
        print(f"Observation  : {reflection['observation']}")
        print(f"Improvement  : {reflection['improvement']}")

        print("━━━━━━━━━━━━━━━━━━━━━━\n")