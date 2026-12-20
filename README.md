# JARVIS

JARVIS is a local-first Python assistant with conversation, local model
inference through Ollama, memory, learning, notes, voice, and basic desktop
and web automation. It is under active development and currently supports a
single user and a single running instance per data directory.

The React frontend described in earlier versions is **not included in this
repository**. The Flask API below is the backend for a separately managed
frontend; this checkout alone does not provide a browser dashboard.

## Backend setup

The following setup and automated tests have been checked with Python 3.11.
From the repository root, create and activate a virtual environment:

```sh
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux:
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Install and start [Ollama](https://ollama.com/), then download the model:

```sh
ollama pull qwen3:4b
python app.py    # Local HTTP API on 127.0.0.1:5000
# Or, instead of app.py:
python main.py   # Desktop voice assistant
```

Run commands from the repository root: storage paths are currently relative to
the working folder. Do not run the voice assistant and API simultaneously on
the same data directory; profile and session state are held in memory.

Microphone input additionally requires PyAudio (`python -m pip install
PyAudio`) and, on some platforms, PortAudio development libraries.
Text-to-speech may require an OS speech engine. **Speech recognition uses
Google's service**, so microphone audio is sent to Google; it is not fully
local. Model inference uses local Ollama by default. Desktop app mappings are
currently Windows-specific; web links use the host's configured browser.

## Local API

The development API listens only on `127.0.0.1:5000`, with Flask debug mode
disabled. Browser CORS origins are limited to localhost and 127.0.0.1 on port
8080. The API is unauthenticated and can read personal data and trigger
computer actions. **Do not expose it on a network, through a reverse proxy,
or over Tailscale.** CORS is not authentication. Secure remote/mobile access,
pairing, and action permissions are not implemented yet.

| Endpoint | Purpose |
| --- | --- |
| `GET /` | Health check |
| `POST /chat` | JSON `{ "message": "Hello" }`; returns `reply`, `state`, and `status` |
| `GET /chat/history` | Recent messages (history is currently trimmed) |
| `GET /notes`, `POST /notes` | Read notes or add JSON `{ "text": "..." }` |
| `GET /memory`, `GET /goals`, `GET /learning` | Read local profile and learning data |
| `POST /planning` | Preview tasks using JSON `{ "action": "open", "target": "calculator" }` |

Request bodies must be JSON objects, up to 64 KiB. A chat response's `status`
can indicate failure even when the HTTP request itself succeeded. API errors
use an `error` field. Automated actions operate on the computer running
JARVIS, not on a browser client.

## Local data and upgrades

Profile, learning progress, recent conversation, memories, summary, and notes
are stored in `memory/` and `notes/` and ignored by Git. New installations
start with a default profile and empty learning progress. File locking and
atomic writes protect individual file operations; they do not make multiple
JARVIS instances or multi-user use safe. Files are not encrypted.

**Before updating an older checkout**, back up `memory/user_model.json` and
`memory/learning_progress.json` outside the repository. Older versions tracked
those files, and Git may remove or block them during an update. Restore your
backups to the same paths afterward if needed. Back up other local data too:
Git does not back up ignored files.

Ignoring files does not erase copies previously committed to Git history or
protect against sharing backups. Review past commits and published copies if
sensitive data was committed.

## Tests and development

```sh
python -m pip install -r requirements-dev.txt
python -m pytest
```

The default suite runs without a model or microphone. See
[DEVELOPER_GUIDE.md](DEVELOPER_GUIDE.md) for the opt-in Ollama test, legacy
manual diagnostics, and storage/security limitations. CI runs the default
suite on Python 3.11.
