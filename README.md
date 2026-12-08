# JARVIS Assistant

A modular, voice-enabled personal AI assistant built step-by-step in Python using OOP architecture, tool calling, local voice processing, and long-term memory.

## Roadmap & Progress
See [PROGRESS.md](PROGRESS.md) for the full 42-day checklist.

## Setup (Windows PowerShell)
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
python src/main.py
```

## Project Structure
- `src/` — Core assistant modules
- `tests/` — Unit tests (`pytest`)
- `PROGRESS.md` — 6-week learning & build tracker
