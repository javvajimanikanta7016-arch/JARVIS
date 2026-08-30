# 🤖 JARVIS

A personal AI assistant built with Python, designed to combine conversational AI, memory, learning, automation, and a modern interactive interface.

JARVIS is currently under active development as a Version 2 project.

---

## ✨ Current Features

### 🧠 AI Conversation

- LLM-powered conversational responses
- Local LLM inference using Ollama
- Context-aware conversation processing
- Conversation prompt building
- Conversation summaries
- Semantic memory recall

### 👤 User Intelligence

- Persistent user model
- Communication preference tracking
- Behavioral preference tracking
- Learning preferences
- Long-term and short-term goals

### 📚 Learning System

- Learning session management
- Lesson planning
- Lesson generation
- Quiz generation
- Answer evaluation
- Lesson progress tracking
- Knowledge graph support

### 💾 Memory

- Persistent user memory
- Persistent conversation memory
- Semantic memory search
- Conversation summaries
- Chat history restoration through the web interface

### 🖥️ Automation

- Open desktop applications
- Open websites
- Google search
- Command parsing and routing
- Workflow-based task execution

### 🎤 Voice

- Microphone input
- Speech recognition
- Text-to-speech
- Voice interaction
- Browser voice interaction through the web interface
- Stop-speaking control

### 🌐 Web Interface

JARVIS now has a separate modern frontend built with React and TypeScript.

The frontend communicates with the Python backend through a Flask API.

Current interface features include:

- Futuristic JARVIS dashboard
- Animated Vibranium Atom
- Chat interface
- Memory panel
- Learning panel
- Goals panel
- Notes panel
- Settings panel
- Listening, thinking, speaking, and idle states
- Persistent conversation history
- Responsive interface

---

## 🏗️ Architecture

JARVIS is split into two main applications:

---
                 JARVIS SYSTEM
                       │
          ┌────────────┴────────────┐
          │                         │
       Backend                  Frontend
       Python                   React/TS
          │                         │
        Flask                  Vite / UI
          │                         │
          └────────────┬────────────┘
                       │
                    HTTP API
                       │
              ┌────────▼────────┐
              │ Conversation    │
              │ Engine          │
              └────────┬────────┘
                       │
        ┌──────────────┼──────────────┐
        │              │              │
      Memory        Learning       User Model
        │              │              │
        └──────────────┼──────────────┘
                       │
                    LLMClient
                       │
                  Ollama / Qwen

## 🛠️ Tech Stack

Backend:

-    Python
-    Flask
-    Ollama
-    Qwen3 4B
-    pyttsx3
-   SpeechRecognition
-    JSON-based local storage
     
Frontend:

-   React 19
-    TypeScript
-    Vite
-    TanStack Start
-    TanStack Router
-    TanStack Query
-    Tailwind CSS
-    Motion
-    Lucide React
-    Radix UI components
-    Recharts
    
Development Tools:

-    Git
-    GitHub
-    Visual Studio Code
-    PowerShell

---

📌 Status

🚧 JARVIS Version 2 — Active Development

Current milestone:
- Python AI Backend       ✅
- Conversation Engine     ✅
- Memory System           ✅
- Learning System         ✅
- User Model              ✅
- Flask API               ✅
- React Frontend          ✅
- Lovable UI              ✅
- Vibranium Atom          ✅
- Chat Integration        ✅
- Persistent Chat         ✅
- Voice Input             ✅
- Voice Output            ✅
- Stop Speaking           ✅

- Performance             🔧
- API Expansion           🔧
- User Authentication     🔜
- Multi-user Support      🔜
- Mobile Application      🔜
- Desktop Packaging       🔜

---
