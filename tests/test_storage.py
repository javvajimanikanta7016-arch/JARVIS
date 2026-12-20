from concurrent.futures import ThreadPoolExecutor
import json

import pytest

from notes.note_manager import NoteManager
from utils.local_store import LocalStore


def test_concurrent_note_updates_do_not_lose_writes(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    NoteManager()

    def write_note(number):
        NoteManager().add_note(f"note {number}")

    with ThreadPoolExecutor(max_workers=8) as pool:
        list(pool.map(write_note, range(40)))
    assert set(NoteManager().get_notes()) == {f"note {i}" for i in range(40)}


def test_failed_replace_preserves_previous_file(tmp_path, monkeypatch):
    store = LocalStore(tmp_path / "data.json")
    store.initialize({"original": True})
    def fail_replace(*args):
        raise OSError("simulated failure")
    monkeypatch.setattr("utils.local_store.os.replace", fail_replace)
    with pytest.raises(OSError):
        store.write({"new": True})
    assert store.read() == {"original": True}
    assert not list(tmp_path.glob(".jarvis-tmp-*"))


def test_corrupt_profile_is_not_silently_reset(tmp_path):
    from brain.user_model.user_model_storage import UserModelStorage
    path = tmp_path / "profile.json"
    path.write_text("{broken", encoding="utf-8")
    with pytest.raises(json.JSONDecodeError):
        UserModelStorage(str(path)).load()
    assert path.read_text(encoding="utf-8") == "{broken"
