"""Locked, atomic local-file storage for the single-user assistant."""
import json
import os
from pathlib import Path
import tempfile

from filelock import FileLock


def atomic_write(path, text):
    """Replace a file only after the complete UTF-8 content has been flushed."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", dir=path.parent,
            prefix=".jarvis-tmp-", delete=False
        ) as stream:
            temporary = stream.name
            stream.write(text)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, path)
    finally:
        if temporary and os.path.exists(temporary):
            os.unlink(temporary)


class LocalStore:
    def __init__(self, path):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.lock = FileLock(str(self.path) + ".lock")

    def initialize(self, default):
        with self.lock:
            if not self.path.exists():
                self._write(default)

    def _read(self):
        return json.loads(self.path.read_text(encoding="utf-8"))

    def _write(self, data):
        atomic_write(self.path, json.dumps(data, indent=4, ensure_ascii=False))

    def read(self):
        with self.lock:
            return self._read()

    def write(self, data):
        with self.lock:
            self._write(data)

    def update(self, operation):
        with self.lock:
            data = self._read()
            result = operation(data)
            self._write(data)
            return result
