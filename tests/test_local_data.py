"""Local data starts clean, persists, and is covered by Git ignore rules."""
import json
from pathlib import Path
import subprocess

from brain.learning_planner import LearningPlanner
from brain.user_model.user_model_manager import UserModelManager


ROOT = Path(__file__).resolve().parents[1]


def test_runtime_data_is_gitignored():
    paths = [
        "memory/user_model.json",
        "memory/learning_progress.json",
        "memory/user_memory.json",
        "memory/conversation_memory.json",
        "memory/conversation_summary.txt",
        "notes/notes.json",
    ]
    result = subprocess.run(
        ["git", "check-ignore", "--no-index", "--stdin"],
        cwd=ROOT, input="\n".join(paths) + "\n", text=True,
        capture_output=True, check=True,
    )
    assert set(result.stdout.splitlines()) == set(paths)
    tracked = subprocess.run(
        ["git", "ls-files", "--", *paths], cwd=ROOT,
        text=True, capture_output=True, check=True,
    )
    assert tracked.stdout == ""


def test_new_profile_and_progress_start_clean_and_persist(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    (tmp_path / "memory").mkdir()

    profile = UserModelManager()
    assert profile.get_all()["goals"]["long_term"] == []
    progress = LearningPlanner()
    assert progress.load() == {}

    profile.observe_goal("I want to learn guitar")
    assert progress.start_learning("python")
    assert progress.complete_current("python")
    saved_progress = progress.load()

    assert UserModelManager().get_all()["goals"]["long_term"] == ["learn guitar"]
    assert LearningPlanner().load() == saved_progress


def test_existing_data_is_not_overwritten_during_initialization(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    (tmp_path / "memory").mkdir()
    progress_path = tmp_path / "memory" / "learning_progress.json"
    existing = {"python": {"completed": ["variables"], "current": "data types"}}
    progress_path.write_text(json.dumps(existing), encoding="utf-8")
    assert LearningPlanner().load() == existing
    assert json.loads(progress_path.read_text(encoding="utf-8")) == existing
