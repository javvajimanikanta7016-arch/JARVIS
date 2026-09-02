from utils.silent_speaker import SilentSpeaker
from jarvis import Jarvis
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
    origins=[
        "http://localhost:8080",
        "http://127.0.0.1:8080",
        "http://192.168.1.2:8080",
        "http://10.91.108.189:8080",
    ],
)


# ==================================================
# JARVIS CORE
# ==================================================

print("Initializing JARVIS backend...")

jarvis = Jarvis(
    speaker=SilentSpeaker()
)
memory = MemoryManager()

print("JARVIS backend initialized.")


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
        print(f"User: {user_input}")

        result = jarvis.core.process(
            user_input
        )

        print(
            f"JARVIS RESULT: {result}"
        )

        reply = result.get("reply")

        if not reply:

            reply = (
                f"{result['action'].capitalize()} "
                f"{result['target']}"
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

        print(repr(error))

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
        host="0.0.0.0",
        port=5000,
        debug=True
    )