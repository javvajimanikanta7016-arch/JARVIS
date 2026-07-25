class LearningSkill:

    def __init__(self, speaker, planner):

        self.speaker = speaker
        self.planner = planner

    def execute(self, command):

       if command["action"] != "conversation":
          return False

       text = command["target"].lower()

       if (
          "finished" in text
           or "completed" in text
           or "done" in text
       ):

           subject = "python"

           self.planner.complete_current(subject)

           lesson = self.planner.current_topic(subject)

           self.speaker.speak(
            f"Great job! Your next lesson is {lesson}."
           )

           return True

       return False