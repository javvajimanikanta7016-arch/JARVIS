from brain.conversation_engine import ConversationEngine


class ConversationSkill:

    def __init__(self,orchestrator):

        self.orchestrator = orchestrator
        
    def execute(self, command):

        if command["action"] != "conversation":
            return False

        self.orchestrator.process(
            command,
            self.orchestrator.engine.context
        ) 

        return True