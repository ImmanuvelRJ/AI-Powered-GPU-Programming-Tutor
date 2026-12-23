# ⚡ **Prompt Path – AI-Powered GPU Programming Tutor**

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![Flask](https://img.shields.io/badge/Backend-Flask-black?logo=flask)
![SQLite](https://img.shields.io/badge/DB-SQLite-blue?logo=sqlite)
![JavaScript](https://img.shields.io/badge/Frontend-Vanilla%20JS-yellow?logo=javascript)
![Monaco Editor](https://img.shields.io/badge/Editor-Monaco-2b579a)
![LLM: Claude 4 Sonnet](https://img.shields.io/badge/LLM-Claude%204%20Sonnet-purple)
![License](https://img.shields.io/badge/License-MIT-green)

---

## ✨ Overview

**Prompt Path** is a web-based **AI tutoring app for GPU-accelerated programming and data science** — covering RAPIDS, cuDF, CuPy, cuML, CUDA Python, and more.  
It combines a guided chat tutor, personalized learning roadmaps, auto-generated exercises, and a built-in Monaco code editor — all in one place — *"Learn GPU computing like a guided conversation — with hands-on practice built in."*

---

## 🎯 Problem Statement

- 📚 **Scattered resources:** GPU learning is fragmented across CUDA, RAPIDS, CuPy, cuML, and performance documentation.
- 🧠 **Steep learning curve:** The jump from pandas/NumPy to GPU equivalents has no structured bridge.
- 🧪 **Painful practice loop:** No quick way to write, test, and iterate on GPU code experiments.
- 🧭 **No personalized path:** Generic tutorials don't adapt to a learner's existing skill level.

---

## 💡 Solution: *Prompt Path – Your GPU Tutor + Practice Sandbox*

| Feature | Description |
|----------|--------------|
| 🧑‍🏫 **Personalized Tutoring** | Onboarding questions build a learning path tailored to your experience level. |
| 💬 **Chat-Based Learning** | Ask questions like "How do I speed up pandas using cuDF?" and get guided explanations. |
| 🧩 **Interactive Exercises** | The tutor auto-generates exercises and opens them directly in the built-in editor. |
| 🧑‍💻 **Built-in Code Runner** | Run Python snippets from the UI via local execution through the Flask backend. |
| 🗂️ **Chat Memory** | Conversations are stored per user in SQLite so context persists across sessions. |
| 🔐 **Login + Signup** | Minimal auth flow to keep user chat histories separate and private. |

---

## 🧰 Tech Stack

| Layer | Technologies |
|-------|---------------|
| **Backend** | Python, Flask, Flask-SocketIO |
| **Database** | SQLite (Login DB + Chat DB) |
| **AI / LLM** | Claude 4 Sonnet (via external API gateway) |
| **Frontend** | HTML (Jinja2 templates), CSS, Vanilla JavaScript |
| **UI Enhancements** | Marked.js (Markdown rendering), Monaco Editor (in-browser coding) |

---

## 🏗️ Technical Architecture
```mermaid
flowchart LR
  U[User Browser] -->|Login / Signup| F[Flask App]
  U -->|Chat Messages| F
  F -->|Store / Retrieve| DB[(SQLite DBs)]
  F -->|Prompt + History| LLM[LLM API Gateway]
  LLM -->|Tutor Response| F
  F -->|JSON Response + Exercise Flag| U
  U -->|Run Code| F
  F -->|subprocess python user_code.py| EXE[Local Execution Output]
  EXE --> F --> U
```

---

## 🗂️ Repo Structure
```
AI-Powered-GPU-Programming-Tutor/
├── FlaskEnd.py                  # Flask server (routes: login, signup, chat, run)
├── Inference.py                 # LLM request + exercise extraction
├── LoginDatabaseAccess.py       # SQLite login helper functions
├── ChatDatabaseAccess.py        # SQLite chat helper functions
├── templates/
│   ├── login.html
│   ├── signup.html
│   └── chat.html
└── static/
    ├── css/
    │   ├── style.css
    │   └── chat.css
    └── js/
        └── script.js
```

---

## ⚙️ Setup Guide

### 1️⃣ Clone Repository
```bash
git clone https://github.com/lekshman-babu/AI-Powered-GPU-Programming-Tutor.git
cd AI-Powered-GPU-Programming-Tutor
```

### 2️⃣ Create Virtual Environment
```bash
python -m venv .venv

# macOS/Linux:
source .venv/bin/activate
# Windows:
.venv\Scripts\activate
```

### 3️⃣ Install Dependencies
```bash
pip install flask flask-socketio requests
```

> `sqlite3`, `subprocess`, and `os` are part of Python's standard library — no extra install needed.

### 4️⃣ Create the Database Folder
```bash
mkdir Database
```

SQLite `.db` files are created automatically on first run.

### 5️⃣ Configure LLM Access

`Inference.py` uses an external API endpoint and bearer token. Move credentials into environment variables:
```python
import os
ACCESS_TOKEN = os.getenv("AIML_ACCESS_TOKEN")
API_URL = os.getenv("AIML_API_URL", "https://api-main-beta.aiml.asu.edu/query")
```

Then export them in your shell:
```bash
# macOS/Linux
export AIML_ACCESS_TOKEN="YOUR_TOKEN_HERE"
export AIML_API_URL="https://api-main-beta.aiml.asu.edu/query"

# Windows PowerShell
setx AIML_ACCESS_TOKEN "YOUR_TOKEN_HERE"
setx AIML_API_URL "https://api-main-beta.aiml.asu.edu/query"
```

---

## ▶️ Run the App
```bash
python FlaskEnd.py
```

Open in browser: `http://127.0.0.1:5000`

---

## 🧪 How To Use

1. **Sign up** to create your account and initialize your personal chat store
2. **Log in** to access your tutor session
3. Start chatting on the **Prompt Path** chat page — ask anything GPU-related
4. When the tutor sends an interactive exercise, **Monaco Editor** opens automatically
5. Click **Run** to execute code and pipe the output back into the chat

---

## 🔐 Security Notes

This project includes a `/run` endpoint that executes Python code server-side via `subprocess`.

| Context | Status |
|---------|--------|
| ✅ Local development | Safe to use |
| ✅ Trusted internal environments | Safe to use |
| 🚫 Public deployment | **Not safe** without sandboxing |

> For any public-facing deployment, add Docker/jail/VM sandboxing, authentication hardening, and strict execution limits. Passwords are currently stored in plaintext (prototype-level auth only).

---

## 📈 Business Impact

| Metric | Impact |
|---------|---------|
| 🧭 **Guided Learning** | Personalized roadmaps replace scattered docs — learners know exactly what to study next. |
| ⚡ **Faster Onboarding** | GPU concepts taught conversationally, dramatically reducing ramp-up time. |
| 🧪 **Practice in Context** | Exercises generated and run inside the same interface — zero context switching. |
| 🗂️ **Persistent Progress** | Chat history preserved across sessions so learners pick up right where they left off. |

---

## 🚀 Prompt Path 2.0 (Roadmap)

- 🔒 Password hashing (bcrypt) + hardened auth flows
- 🧰 `requirements.txt` + one-command setup script
- 🧠 Model provider selection (OpenAI / Anthropic / local LLMs)
- 🖥️ GPU execution mode via Docker with CUDA base image
- 📊 User progress tracking + quiz scoring persistence
- 🧪 Containerized code execution sandbox for safe public deployment

---

## 🧑‍💻 Author

**Immanuvel Raja Nicholas Mani** — Ira A. Fulton School of Engineering, Arizona State University

---

## 🪪 License

This project is licensed under the **MIT License**.  
See `LICENSE` for details.

---

> ⚡ *"Learn GPU computing like a guided conversation — with hands-on practice built in." — Prompt Path*
