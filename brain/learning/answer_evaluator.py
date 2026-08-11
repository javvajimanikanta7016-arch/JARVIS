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

Evaluate whether the student's answer demonstrates a correct understanding
of the lesson.

If the answer is correct, reply exactly:

CORRECT

If the answer is incorrect, reply exactly:

WRONG: <short explanation of what is wrong>

Do not give a long explanation.
Do not ask another question.
"""