<div align="center">

# 🤖 JARVIS

### Your personal AI assistant, built to run close to home.

**Local models · Personal memory · Learning · Voice · Automation**

[Getting started](#-getting-started) · [Architecture](#-how-jarvis-works) · [Technology](#-technology-stack) · [Privacy](#-privacy--security)

</div>

---

JARVIS is a **local-first AI assistant** that combines conversation, learning, memory, notes, voice, and basic automation. It uses Ollama for local model inference and stores its personal data on the computer running the backend.

> **Project status:** Active development. JARVIS currently supports one user and one running instance per data directory. Secure mobile access and one-click desktop packaging are not yet implemented.

## ✨ What JARVIS can do

- **Talk and listen** — chat through the API or use the desktop voice assistant.
- **Remember context** — keep recent conversation, a summary, and a local user profile.
- **Learn together** — work through lessons and quizzes and track learning progress.
- **Take notes and track goals** — keep personal information on your computer.
- **Take action** — open supported desktop applications and websites or perform web searches.

The browser interface lives in a separate repository: **[vibranium-pulse](https://github.com/javvajimanikanta7016-arch/vibranium-pulse)**. This repository contains the Python backend and does not include the React frontend.

## 🧭 How JARVIS works

```mermaid
flowchart TD
    User([You]) --> Web["Browser frontend<br/>(separate repository)"]
    User --> Voice["Desktop voice input<br/>(main.py)"]
    Web -->|Local HTTP| API["Flask API<br/>(app.py)"]
    API --> Turn["Shared turn handler<br/>(Jarvis.process_turn)"]
    Voice --> Turn
    Turn --> Core["Parse, reason<br/>and plan"]
    Core --> Router["Task executor<br/>and skill router"]
    Router --> Conversation["Conversation<br/>and context"]
    Router --> Learning["Lessons<br/>and quizzes"]
    Router --> Actions["Apps, websites,<br/>search and notes"]
    Conversation --> Model["Ollama<br/>qwen3:4b"]
    Learning --> Model
    Turn <--> Data[("Local profile, memory,<br/>history and notes")]
    Learning <--> Data
    Actions <--> Data
    Turn -->|Reply| API
    Turn -->|Speech| Voice
    API -->|JSON response| Web
```

The diagram is a simplified view: not every request uses every component or calls the model. Desktop actions run on the **computer hosting JARVIS**, not on the browser device.

## 🛠 Technology stack

| Layer | Technologies |
| --- | --- |
| **Backend** | Python, Flask, Flask-CORS |
| **Local AI** | Ollama, Qwen3 4B (`qwen3:4b`) |
| **Voice** | SpeechRecognition, pyttsx3; optional PyAudio for microphone input |
| **Storage** | Local JSON and text files, filelock, atomic file replacement |
| **Frontend** | React and TypeScript, maintained separately in [vibranium-pulse](https://github.com/javvajimanikanta7016-arch/vibranium-pulse) |
| **Testing & CI** | pytest, GitHub Actions |

## 🚀 Getting started

### Prerequisites

- Python 3.11 is used by CI; run the commands below from the repository root.
- [Ollama](https://ollama.com/) installed and running.
- Node.js and npm if you want to run the separate browser frontend.
- For microphone input: PyAudio and a working microphone. Some platforms also need PortAudio development libraries; text-to-speech may need an OS speech engine.

### 1. Set up the backend

Create a virtual environment **only if you don't already have one**:

```powershell
# Windows PowerShell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

```bash
# macOS / Linux
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

If PowerShell blocks activation, review your system's execution policy or invoke the environment's Python directly: `.\.venv\Scripts\python.exe -m pip install -r requirements.txt`.

### 2. Download the model and start JARVIS

```bash
ollama pull qwen3:4b
python app.py
```

With Ollama running, the backend listens at **http://127.0.0.1:5000/**. Open that address on the same computer to see the health check. Keep this terminal open while using the API. The model name is currently set in `jarvis.py`.

For the **desktop voice assistant instead**, stop the API and run `python main.py` from the repository root. Do not run both against the same data directory: profile and session state are held in memory.

### 3. Connect the browser frontend

Clone or open [vibranium-pulse](https://github.com/javvajimanikanta7016-arch/vibranium-pulse) in a separate terminal, install its dependencies, and start its development server. For example, in Windows PowerShell:

```powershell
npm.cmd install
npm.cmd run dev -- --port 8080 --strictPort
```

Open **http://localhost:8080** on the computer running JARVIS. Configure the frontend API address as `http://127.0.0.1:5000`; if it still points to an old hotspot IP, update the setting in the frontend. The backend currently allows browser origins `http://localhost:8080` and `http://127.0.0.1:8080` only. The frontend and backend are separate processes during development.

### 4. Try the API directly

With the backend running, open another PowerShell terminal:

```powershell
Invoke-RestMethod -Method Post `
  -Uri http://127.0.0.1:5000/chat `
  -ContentType "application/json" `
  -Body '{"message":"Hello"}'
```

The response includes `reply`, `state`, and `status`. Check recent history at `http://127.0.0.1:5000/chat/history`.

## 🔌 Local API at a glance

| Endpoint | Purpose |
| --- | --- |
| `GET /` | Health check |
| `POST /chat` | Send JSON `{ "message": "Hello" }` |
| `GET /chat/history` | Retrieve recent messages; history is currently trimmed |
| `GET /notes`, `POST /notes` | Read notes or add JSON `{ "text": "..." }` |
| `GET /memory`, `GET /goals`, `GET /learning` | Read local profile and learning data |
| `POST /planning` | Preview tasks with JSON `{ "action": "open", "target": "calculator" }` |

Request bodies must be JSON objects, up to 64 KiB. A chat response's `status` can indicate failure even when the HTTP request itself succeeded. API errors use an `error` field.

## 🔒 Privacy & security

**Local-first doesn't mean fully offline or automatically secure.**

- **Local model:** Ollama runs the configured model on your computer.
- **Local data:** Profile, learning progress, recent conversations, memories, summary, and notes are stored in `memory/` and `notes/`. Runtime files are ignored by Git but **are not encrypted**.
- **Voice exception:** The desktop listener uses Google's speech recognition service, so microphone audio is sent to Google. It is not fully local.
- **Local-only API:** Flask binds to `127.0.0.1` with debug mode disabled. It has **no authentication** and can access personal data and trigger actions. Do not expose it to the network, a reverse proxy, Tailscale, or the public internet. CORS is not authentication.
- **Single instance:** File locking and atomic writes protect individual operations, but they do not provide multi-user or multi-instance safety. Run only one JARVIS process per data directory.

### Backups and upgrades

**Before updating an older checkout**, back up `memory/user_model.json` and `memory/learning_progress.json` outside the repository. Older versions tracked these files, so Git may remove or block them during an update. Restore your backups to the same paths afterward if needed. Back up other local data too: Git does not back up ignored files.

Ignoring files does not erase copies previously committed to Git history or protect shared backups. Review past commits and published copies if sensitive data was committed.

## 🧪 Testing & development

```bash
python -m pip install -r requirements-dev.txt
python -m pytest
```

The default suite uses mocks and temporary data; it does not require a model or microphone. See [DEVELOPER_GUIDE.md](DEVELOPER_GUIDE.md) for development guidance, the opt-in Ollama test, and legacy manual diagnostics.

---

<div align="center">
  Built to learn, assist, and grow — one conversation at a time.
</div>
