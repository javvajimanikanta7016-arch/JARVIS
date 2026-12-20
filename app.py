"""Local, unauthenticated single-user API. Do not expose to the network."""
from flask import Flask, jsonify, request
from flask_cors import CORS

from jarvis import Jarvis
from utils.silent_speaker import SilentSpeaker

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 64 * 1024
CORS(app, origins=["http://localhost:8080", "http://127.0.0.1:8080"])

jarvis = Jarvis(speaker=SilentSpeaker())
memory = jarvis.memory


def json_object():
    data = request.get_json(silent=True)
    return data if isinstance(data, dict) else None


@app.errorhandler(413)
def request_too_large(_error):
    return jsonify({"error": "Request body is too large."}), 413


@app.get("/")
def home():
    return jsonify(status="online", service="Jarvis", message="Jarvis backend is running.")


@app.post("/chat")
def chat():
    data = json_object()
    if data is None:
        return jsonify(error="Request body must be a JSON object."), 400
    user_input = data.get("message")
    if not isinstance(user_input, str) or not user_input.strip():
        return jsonify(error="Message must be a non-empty string."), 400
    try:
        result = jarvis.process_turn(user_input.strip())
        return jsonify(reply=result["reply"], state="speaking", status=result["status"])
    except Exception:
        app.logger.error("Chat processing failed")
        return jsonify(error="Jarvis encountered an internal error."), 500


@app.get("/chat/history")
def chat_history():
    try:
        return jsonify(messages=memory.load_conversation())
    except Exception:
        app.logger.error("Failed to load chat history")
        return jsonify(error="Unable to load conversation history."), 500


@app.get("/notes")
def get_notes():
    try:
        return jsonify(notes=jarvis.notes.get_notes())
    except Exception:
        app.logger.error("Failed to load notes")
        return jsonify(error="Unable to load notes."), 500


@app.post("/notes")
def add_note():
    data = json_object()
    if data is None:
        return jsonify(error="Request body must be a JSON object."), 400
    text = data.get("text")
    if not isinstance(text, str) or not text.strip():
        return jsonify(error="Note text must be a non-empty string."), 400
    try:
        jarvis.notes.add_note(text.strip())
        return jsonify(success=True)
    except Exception:
        app.logger.error("Failed to add note")
        return jsonify(error="Unable to add note."), 500


@app.get("/memory")
def get_memory():
    return jsonify(jarvis.user_model.get_all())


@app.get("/goals")
def get_goals():
    return jsonify(jarvis.user_model.get_all().get("goals", {"long_term": [], "short_term": []}))


@app.get("/learning")
def get_learning():
    try:
        return jsonify(jarvis.learning_planner.load())
    except Exception:
        app.logger.error("Failed to load learning progress")
        return jsonify(error="Unable to load learning progress."), 500


@app.post("/planning")
def generate_plan():
    data = json_object()
    if data is None:
        return jsonify(error="Request body must be a JSON object."), 400
    action = data.get("action")
    target = data.get("target", "")
    if not isinstance(action, str) or not action.strip():
        return jsonify(error="action must be a non-empty string"), 400
    if not isinstance(target, str):
        return jsonify(error="target must be a string"), 400
    tasks = jarvis.goal_planner.generator.generate({"action": action.strip(), "target": target.strip()})
    return jsonify([task.__dict__ for task in tasks])


if __name__ == "__main__":
    # The API has no authentication; never expose this server to the network.
    app.run(host="127.0.0.1", port=5000, debug=False)
