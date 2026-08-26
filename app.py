from flask import Flask, request, jsonify

from brain.llm import LLMClient
from brain.context_manager import ContextManager
from memory.memory_manager import MemoryManager
from brain.learning.learning_manager import LearningManager


app = Flask(__name__)


# --------------------------------------------------
# Initialize Jarvis backend components
# --------------------------------------------------

brain = LLMClient("qwen3:4b")

context = ContextManager()

memory = MemoryManager()


# --------------------------------------------------
# Health check
# --------------------------------------------------

@app.route("/", methods=["GET"])
def home():

    return jsonify({
        "status": "online",
        "service": "Jarvis",
        "message": "Jarvis backend is running."
    })


# --------------------------------------------------
# Chat
# --------------------------------------------------

@app.route("/chat", methods=["POST"])
def chat():

    data = request.get_json()

    if not data:

        return jsonify({
            "error": "Request body is missing."
        }), 400

    user_input = data.get("message")

    if not user_input:

        return jsonify({
            "error": "Message is required."
        }), 400

    try:

        # Add user message to memory
        memory.add_message(
            "user",
            user_input
        )

        # Temporary prompt
        prompt = (
            "You are Jarvis, a personal AI assistant.\n"
            "Answer naturally and clearly.\n\n"
            f"User: {user_input}\n"
            "Jarvis:"
        )

        reply = brain.ask_once(prompt)

        # Store Jarvis response
        memory.add_message(
            "assistant",
            reply
        )

        return jsonify({
            "reply": reply,
            "state": "speaking"
        })

    except Exception as error:

        print(
            f"[API ERROR] {error}"
        )

        return jsonify({
            "error": "Jarvis encountered an internal error."
        }), 500


# --------------------------------------------------
# Start server
# --------------------------------------------------

if __name__ == "__main__":

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )