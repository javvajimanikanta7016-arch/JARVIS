from brain.goal_planner import GoalPlanner
from brain.task_executor import TaskExecutor


class JarvisCore:

    def __init__(
        self,
        parser,
        capability_selector,
        workflow_selector,
        reasoning_engine,
        goal_planner,
        task_executor,
    ):
        self.parser = parser
        self.capability_selector = capability_selector
        self.workflow_selector = workflow_selector
        self.reasoning_engine = reasoning_engine
        self.goal_planner = goal_planner
        self.task_executor = task_executor

    def process(self, user_input):
        """
        Process one user command through the shared JARVIS pipeline.

        Returns:
            dict:
                {
                    "handled": bool,
                    "action": str,
                    "target": str,
                    "reply": str | None,
                    "status": str,
                }
        """

        command = self.parser.parse(user_input)

        if not command:
            return {
                "handled": False,
                "action": None,
                "target": None,
                "reply": None,
                "status": "unhandled",
            }

        capability = self.capability_selector.select(command)

        print(f"[Capability] {capability}")

        workflow = self.workflow_selector.select(capability)

        print(f"[Workflow] {workflow}")

        reason = self.reasoning_engine.reason(
            capability,
            workflow,
            command,
        )

        self.reasoning_engine.display(reason)

        if not self.reasoning_engine.should_execute(reason):
            return {
                "handled": True,
                "action": command["action"],
                "target": command["target"],
                "reply": "Could you please clarify your request?",
                "status": "clarification_required",
            }

        plan = self.goal_planner.create_plan(command)

        executed_plan = self.task_executor.execute(plan)

        return {
            "handled": True,
            "action": command["action"],
            "target": command["target"],
            "reply": self._extract_reply(executed_plan),
            "status": self._extract_status(executed_plan),
        }

    @staticmethod
    def _extract_reply(plan):

        for task in plan:

            result = getattr(
                task,
                "result",
                None
            )

            if isinstance(result, str) and result.strip():
                return result.strip()

        return None

    @staticmethod
    def _extract_status(plan):
        if not plan:
            return "completed"

        if any(
            getattr(task, "status", None) == "failed"
            for task in plan
        ):
            return "failed"

        if any(
            getattr(task, "status", None) == "completed"
            for task in plan
        ):
            return "completed"

        return "unknown"