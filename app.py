from flask import Flask, request, jsonify
from flask_cors import CORS

from brain.llm import LLMClient

from brain.context_manager import ContextManager
from brain.conversation_engine import ConversationEngine

from brain.learning_planner import LearningPlanner
from brain.session_manager import SessionManager

from brain.knowledge.knowledge_graph import KnowledgeGraph

from brain.learning.learning_manager import LearningManager
from brain.learning.lesson_generator import LessonGenerator
from brain.learning.quiz_generator import QuizGenerator
from brain.learning.answer_evaluator import AnswerEvaluator

from brain.user_model.user_model_manager import UserModelManager

from memory.memory_manager import MemoryManager


app = Flask(__name__)
CORS(
    app,
    resources={
        r"/*": {
            "origins": "http://localhost:8080"
        }
    }
)


# ==================================================
# JARVIS CORE
# ==================================================

print("Initializing JARVIS backend...")


# -------------------------
# LLM
# -------------------------

brain = LLMClient(
    "qwen3:4b"
)


# -------------------------
# Context
# -------------------------

context = ContextManager()


# -------------------------
# Memory
# -------------------------

memory = MemoryManager()


# -------------------------
# Session
# -------------------------

session = SessionManager()


# -------------------------
# Learning
# -------------------------

learning_planner = LearningPlanner()

knowledge_graph = KnowledgeGraph()

lesson_generator = LessonGenerator(
    brain
)

quiz_generator = QuizGenerator()

answer_evaluator = AnswerEvaluator()


learning_manager = LearningManager(
    learning_planner,
    knowledge_graph,
    session,
    lesson_generator,
    quiz_generator,
    answer_evaluator,
    brain
)


# -------------------------
# User Model
# -------------------------

user_model = UserModelManager()


# -------------------------
# Conversation Engine
# -------------------------

conversation_engine = ConversationEngine(
    llm=brain,
    context_manager=context,
    memory=memory,
    learning_manager=learning_manager,
    user_model=user_model
)


print("JARVIS backend initialized.")
print()


# ==================================================
# HEALTH CHECK
# ==================================================

@app.route(
    "/",
    methods=["GET"]
)
def home():

    return jsonify({
        "status": "online",
        "service": "Jarvis",
        "message": "Jarvis backend is running."
    })


# ==================================================
# CHAT
# ==================================================

@app.route(
    "/chat",
    methods=["POST"]
)
def chat():

    data = request.get_json(
        silent=True
    )

    if not data:

        return jsonify({
            "error": "Request body is missing."
        }), 400


    user_input = data.get(
        "message"
    )


    if not isinstance(
        user_input,
        str
    ):

        return jsonify({
            "error": "Message must be a string."
        }), 400


    user_input = user_input.strip()


    if not user_input:

        return jsonify({
            "error": "Message is required."
        }), 400


    try:

        print()
        print("========================================")
        print("JARVIS WEB REQUEST")
        print("========================================")

        print(
            f"User: {user_input}"
        )


        # ------------------------------------------
        # Process through the real conversation engine
        # ------------------------------------------

        reply = conversation_engine.process(
            user_input
        )


        print(
            f"Jarvis: {reply}"
        )


        return jsonify({
            "reply": reply,
            "state": "speaking"
        })


    except Exception as error:

        print()
        print("========================================")
        print("JARVIS API ERROR")
        print("========================================")

        print(
            repr(error)
        )


        return jsonify({
            "error": "Jarvis encountered an internal error."
        }), 500

# ==================================================
# CHAT HISTORY
# ==================================================

@app.route(
    "/chat/history",
    methods=["GET"]
)
def chat_history():

    try:

        conversation = memory.load_conversation()

        return jsonify({
            "messages": conversation
        })

    except Exception as error:

        print(
            f"[API ERROR] Failed to load chat history: {error}"
        )

        return jsonify({
            "error": "Unable to load conversation history."
        }), 500

# ==================================================
# START SERVER
# ==================================================

if __name__ == "__main__":

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )