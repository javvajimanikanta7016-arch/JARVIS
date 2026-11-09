from utils.silent_speaker import SilentSpeaker
from jarvis import Jarvis
from flask import Flask, json, request, jsonify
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
        "http://10.37.165.189:8080",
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
# NOTES
# ==================================================

@app.route(
    "/notes",
    methods=["GET"]
)
def get_notes():

    try:

        notes = jarvis.notes.get_notes()

        return jsonify({
            "notes": notes
        })

    except Exception as error:

        print(
            f"[API ERROR] Failed to load notes: {error}"
        )

        return jsonify({
            "error": "Unable to load notes."
        }), 500


@app.route(
    "/notes",
    methods=["POST"]
)
def add_note():

    data = request.get_json(
        silent=True
    )

    if not data:

        return jsonify({
            "error": "Request body is missing."
        }), 400

    text = data.get("text")

    if not isinstance(text, str) or not text.strip():

        return jsonify({
            "error": "Note text is required."
        }), 400

    try:

        jarvis.notes.add_note(
            text.strip()
        )

        return jsonify({
            "success": True
        })

    except Exception as error:

        print(
            f"[API ERROR] Failed to add note: {error}"
        )

        return jsonify({
            "error": "Unable to add note."
        }), 500

# ==================================================
# START SERVER
# ==================================================

@app.get("/memory")
def get_memory():
    return jsonify(jarvis.user_model.get_all())

@app.get("/goals")
def get_goals():
    memory = jarvis.user_model.get_all()

    return jsonify(memory.get("goals", {
        "long_term": [],
        "short_term": []
    }))

@app.get("/learning")
def get_learning():
    path = "memory/learning_progress.json"

    try:
        with open(path, "r", encoding="utf-8") as file:
            return jsonify(json.load(file))
    except FileNotFoundError:
        return jsonify({})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.post("/planning")
def generate_plan():
    data = request.get_json() or {}

    action = data.get("action")
    target = data.get("target")

    if not action:
        return jsonify({"error": "action is required"}), 400

    if target is None:
        target = ""

    command = {
        "action": action,
        "target": target
    }

    tasks = jarvis.goal_planner.generator.generate(command)

    return jsonify([task.__dict__ for task in tasks])

if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )