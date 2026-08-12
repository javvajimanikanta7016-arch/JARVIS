from brain.learning.lesson_state import LessonState


class LearningManager:

    def __init__(
        self,
        planner,
        knowledge_graph,
        session_manager,
        lesson_generator,
        quiz_generator,
        answer_evaluator,
        llm
    ):

        self.planner = planner
        self.graph = knowledge_graph
        self.session = session_manager

        self.lesson_state = LessonState()

        self.lesson_generator = lesson_generator
        self.quiz_generator = quiz_generator
        self.answer_evaluator = answer_evaluator

        self.llm = llm

        # -----------------------------
        # Quiz state
        # -----------------------------

        self.quiz_question = None
        self.quiz_lesson = None
        self.waiting_for_answer = False

    # ---------------------------------
    # Active lesson
    # ---------------------------------

    def get_active_lesson(self):

        session = self.session.get()

        if session is None:
            return None

        if not session.is_active():
            return None

        return session.current()

    # ---------------------------------
    # Start learning
    # ---------------------------------

    def start_learning(self, subject):

        if not self.planner.start_learning(subject):
            return None

        lesson = self.planner.current_topic(subject)

        self.session.start_learning(
            subject,
            lesson
        )

        # Reset quiz state
        self.quiz_question = None
        self.quiz_lesson = None
        self.waiting_for_answer = False

        return lesson

    def resume_learning(self, subject):
        session = self.session.get()

        if session is None:
            return None

        if not session.is_active():
            return None

        if session.subject != subject:
            return None

        lesson = session.current()

        if lesson is None:
            return None

        # Reset quiz state when resuming
        self.quiz_question = None
        self.quiz_lesson = None
        self.waiting_for_answer = False

        return lesson

    # ---------------------------------
    # Teach current lesson
    # ---------------------------------

    def teach_current_lesson(self, subject):

        lesson = self.planner.current_topic(subject)

        if lesson is None:
            return None

        content = self.lesson_generator.generate(
            lesson
        )

        self.lesson_state.load(content)

        return self.lesson_state.next()

    # ---------------------------------
    # Next lesson section
    # ---------------------------------

    def next_section(self):

        return self.lesson_state.next()

    # ---------------------------------
    # Generate quiz
    # ---------------------------------

    def generate_quiz(self, lesson):

        prompt = self.quiz_generator.generate(
            lesson
        )

        question = self.llm.ask_once(prompt)

        self.quiz_question = question
        self.quiz_lesson = lesson
        self.waiting_for_answer = True

        return question

    # ---------------------------------
    # Check if waiting for quiz answer
    # ---------------------------------

    def is_waiting_for_answer(self):

        return self.waiting_for_answer

    # ---------------------------------
    # Get current quiz question
    # ---------------------------------

    def get_quiz_question(self):

        return self.quiz_question

    # ---------------------------------
    # Evaluate answer
    # ---------------------------------

    def evaluate_answer(self, answer):

        if not self.waiting_for_answer:
            return None

        prompt = self.answer_evaluator.evaluate(
            self.quiz_lesson,
            self.quiz_question,
            answer
        )

        result = self.llm.ask_once(prompt)

        print("\n[Quiz Evaluation]")
        print(result)

    # -----------------------------
    # Determine result type
    # -----------------------------

        if result.startswith("RESULT: CORRECT"):

            self.clear_quiz()

            return {
                "status": "correct",
                "message": result
            }

        if result.startswith("RESULT: PARTIAL"):

            return {
                "status": "partial",
                "message": result
            }

        if result.startswith("RESULT: WRONG"):

            return {
                "status": "wrong",
                "message": result
            }

    # Fallback
        return {
            "status": "unknown",
            "message": result
        }

    # ---------------------------------
    # Clear quiz
    # ---------------------------------

    def clear_quiz(self):

        self.quiz_question = None
        self.quiz_lesson = None
        self.waiting_for_answer = False

    # ---------------------------------
    # Complete current lesson
    # ---------------------------------

    def complete_current_lesson(self, subject):

        self.planner.complete_current(subject)

        lesson = self.planner.current_topic(subject)

        if lesson:

            session = self.session.get()

            if session:
                session.update_lesson(lesson)

        self.clear_quiz()

        return lesson

    