from brain.context_extractor import ContextExtractor
import json


class ConversationSkill:

    def __init__(self, speaker, llm, context_manager):
        self.speaker = speaker
        self.llm = llm
        self.extractor = ContextExtractor(llm)
        self.context = context_manager

    def execute(self, command):
        if command["action"] != "conversation":
            return False

        context = self.extractor.extract(command["target"],self.context)
        context = json.loads(context)
        print(context)

        if context.get("has_context"):
            if context.get("topic") is not None:
                self.context.start_new_topic(context["topic"])
            if context.get("subtopic") is not None:
                self.context.set_subtopic(context["subtopic"])

        print("Current Topic:", self.context.get_topic())
        print("Current Subtopic:", self.context.get_subtopic())

        reply = self.llm.ask(command["target"])

        self.speaker.speak(reply)

        return True