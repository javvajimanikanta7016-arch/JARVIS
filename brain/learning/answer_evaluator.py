class AnswerEvaluator:

    def evaluate(self, lesson, question, answer):

        return f"""
You are evaluating a beginner student's answer.

Lesson:
{lesson}

Question:
{question}

Student Answer:
{answer}

Evaluate the answer based ONLY on the lesson and question.

Return your response in exactly this format:

RESULT: CORRECT
FEEDBACK: <short explanation>

OR

RESULT: PARTIAL
FEEDBACK: <explain what the student got right and what is missing>
HINT: <small hint that helps them answer correctly>

OR

RESULT: WRONG
FEEDBACK: <briefly explain the mistake>
HINT: <small hint without directly giving the answer>

Rules:
- Be encouraging.
- Do not insult the student.
- Do not give unnecessary information.
- For a correct answer, do not provide a hint.
- For a partial or wrong answer, help the student learn rather than simply saying they are wrong.
- Keep the feedback beginner-friendly.
"""