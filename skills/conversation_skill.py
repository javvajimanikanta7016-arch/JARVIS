from brain.conversation_engine import ConversationEngine


class ConversationSkill:

    def __init__(self, speaker, llm, context_manager, memory,summarizer,learning_planner):

        self.speaker = speaker

        self.engine = ConversationEngine(
            llm,
            context_manager,
            memory,
            learning_planner
        )
        self.memory = memory
        self.learning_planner = learning_planner
        self.summarizer = summarizer
        
    def execute(self, command):

        if command["action"] != "conversation":
            return False

        self.learning_planner.start_learning("python")

        topic = self.learning_planner.current_topic("python")

        reply = self.engine.process(f"Teach me python.\nCurrent_topic: {topic}")

        self.memory.add_message(
            "assistant",
            reply
        )
        conversation = self.memory.load_conversation()

        if len(conversation) >= 4:

           summary = self.summarizer.summarize(
               conversation
        )

        self.memory.save_summary(summary)

        self.memory.trim_conversation()
        self.speaker.speak(reply)

        return True