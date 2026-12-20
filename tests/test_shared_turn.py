"""Turn integration tests: no microphone, network, or real user files required."""
import importlib
from unittest.mock import Mock

import pytest

from jarvis import Jarvis
from utils.silent_speaker import SilentSpeaker


@pytest.fixture
def assistant(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    (tmp_path / "memory").mkdir()
    jarvis = Jarvis(speaker=SilentSpeaker())
    jarvis.brain.ask_once = Mock(return_value="A test answer.")
    return jarvis


@pytest.fixture
def client(assistant, monkeypatch):
    # app's import-time initialization is contained in the temporary directory.
    api = importlib.import_module("app")
    monkeypatch.setattr(api, "jarvis", assistant)
    monkeypatch.setattr(api, "memory", assistant.memory)
    return api.app.test_client()


def test_web_chat_persists_both_sides_and_history(client):
    response = client.post("/chat", json={"message": "Hello there"})
    assert response.status_code == 200
    assert response.json["reply"] == "A test answer."
    messages = client.get("/chat/history").json["messages"]
    assert [(m["role"], m["text"]) for m in messages] == [
        ("user", "Hello there"), ("assistant", "A test answer.")
    ]


def test_web_clarification_preserves_original_user_message(client, assistant):
    first = client.post("/chat", json={"message": "What is a variable?"})
    assert "Python" in first.json["reply"]
    second = client.post("/chat", json={"message": "python"})
    assert second.json["reply"] == "A test answer."
    assert "variable" in assistant.brain.ask_once.call_args.args[0].lower()
    assert "python" in assistant.brain.ask_once.call_args.args[0].lower()
    messages = client.get("/chat/history").json["messages"]
    assert [m["text"] for m in messages if m["role"] == "user"] == [
        "What is a variable?", "python"
    ]


def test_goal_responses_and_profile_are_shared(client, assistant):
    reply = client.post("/chat", json={"message": "I want to learn guitar"}).json["reply"]
    assert "learn guitar" in reply
    assert "learn guitar" in assistant.user_model.get_all()["goals"]["long_term"]
    assert client.get("/chat/history").json["messages"][-1]["text"] == reply


def test_learning_skill_speech_is_returned_to_web(client, assistant):
    assistant.learning_manager.resume_learning = Mock(return_value=None)
    assistant.learning_manager.start_learning = Mock(return_value="variables")
    assistant.learning_manager.teach_current_lesson = Mock(return_value="Lesson content.")
    response = client.post("/chat", json={"message": "learn python"})
    assert response.json["reply"] == "Lesson content."
    assert client.get("/chat/history").json["messages"][-1]["text"] == "Lesson content."


def test_multiple_spoken_messages_are_combined(assistant):
    def handle(_text, command=None):
        assistant.speaker.speak("First part")
        assistant.speaker.speak("Second part")
        return {"handled": True, "action": "learning", "target": "python",
                "reply": None, "status": "completed"}
    assistant.core.process = handle
    result = assistant.process_turn("learn python")
    assert result["reply"] == "First part\n\nSecond part"
    assert assistant.memory.load_conversation()[-1]["text"] == result["reply"]


def test_direct_self_answer_is_not_duplicated(assistant):
    assistant.conversation_engine.self_knowledge.answer_direct = Mock(return_value="Direct answer.")
    result = assistant.process_turn("Hello there")
    assert result["reply"] == "Direct answer."
    assert [m["text"] for m in assistant.memory.load_conversation()] == [
        "Hello there", "Direct answer."
    ]


def test_cli_uses_shared_turn_and_stops_on_goodbye(assistant):
    assistant.listener = Mock()
    assistant.listener.listen.side_effect = ["Hello there", "goodbye"]
    assistant.run()
    messages = assistant.memory.load_conversation()
    assert [m["text"] for m in messages] == [
        "Hello there", "A test answer.", "goodbye", "Goodbye!"
    ]


def test_failed_task_is_not_presented_as_success(assistant):
    assistant.core.process = Mock(return_value={
        "handled": True, "action": "open", "target": "missing",
        "reply": None, "status": "failed"
    })
    assert "couldn't complete" in assistant.process_turn("open missing")["reply"]


@pytest.mark.parametrize("route", ["/chat", "/notes", "/planning"])
@pytest.mark.parametrize("payload", [[], [1], "text", 42, None, {}])
def test_api_rejects_invalid_bodies(client, route, payload):
    response = client.post(route, json=payload)
    assert response.status_code == 400


@pytest.mark.parametrize("payload", [
    {"action": 123}, {"action": ""}, {"action": "open", "target": []},
    {"action": "open", "target": None},
])
def test_planning_rejects_wrong_types(client, payload):
    assert client.post("/planning", json=payload).status_code == 400


def test_oversized_request_is_rejected(client):
    assert client.post("/chat", json={"message": "x" * 70000}).status_code == 413


def test_learning_error_does_not_leak_exception(client, assistant):
    assistant.learning_planner.load = Mock(side_effect=ValueError("sensitive text"))
    response = client.get("/learning")
    assert response.status_code == 500
    assert "sensitive text" not in response.get_data(as_text=True)


def test_failed_open_returns_failed_status(client, assistant):
    assistant.router.skills[0].apps.open_app = Mock(return_value=False)
    assistant.router.skills[0].web.open_website = Mock(return_value=False)
    response = client.post("/chat", json={"message": "open missing"})
    assert response.json["status"] == "failed"
    assert "couldn't complete" in response.json["reply"]


def test_quiz_answer_uses_learning_skill_and_advances(assistant):
    assistant.learning_manager.is_waiting_for_answer = Mock(return_value=True)
    assistant.learning_manager.evaluate_answer = Mock(return_value={"status": "correct", "message": "Correct!"})
    assistant.learning_manager.complete_current_lesson = Mock(return_value="loops")
    assistant.learning_manager.teach_current_lesson = Mock(return_value="About loops.")
    assistant.session.get = Mock(return_value=type("Session", (), {"subject": "python"})())
    result = assistant.process_turn("a list")
    assert "Correct!" in result["reply"]
    assert "About loops." in result["reply"]
    assistant.learning_manager.complete_current_lesson.assert_called_once_with("python")


def test_new_request_during_quiz_routes_normally(assistant):
    assistant.learning_manager.waiting_for_answer = True
    assistant.learning_manager.clear_quiz = Mock(wraps=assistant.learning_manager.clear_quiz)
    assistant.router.skills[0].apps.open_app = Mock(return_value=True)
    result = assistant.process_turn("open calculator")
    assert result["reply"] == "Opening calculator"
    assistant.learning_manager.clear_quiz.assert_called_once()


def test_chat_does_not_log_private_content(client, capsys):
    private_text = "private banana submarines"
    client.post("/chat", json={"message": private_text})
    captured = capsys.readouterr()
    assert private_text not in captured.out
    assert private_text not in captured.err


def test_summary_failure_does_not_fail_saved_turn(client, assistant):
    assistant.memory.messages_since_summary = 8
    assistant.summarizer.summarize = Mock(side_effect=RuntimeError("private details"))
    response = client.post("/chat", json={"message": "Hello there"})
    assert response.status_code == 200
    assert response.json["reply"] == "A test answer."
    assert len(client.get("/chat/history").json["messages"]) == 2
    assert assistant.memory.messages_since_summary == 10
