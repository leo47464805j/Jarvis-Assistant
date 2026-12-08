# JARVIS Assistant — 42-Day Build & Learning Tracker

Track progress by replacing `- [ ]` with `- [x]` and committing after each day!

---

## Week 1: Real-World Python & OOP Architecture
- [ ] **Day 1**: Setup `venv`, `git`, `.gitignore`, `.env`, and run `src/main.py`
- [ ] **Day 2**: Learn Type Hints & `pydantic` (`Message` and `ToolResult` models)
- [ ] **Day 3**: Call a free REST API (Open-Meteo / Wikipedia) using `httpx` + parse JSON
- [ ] **Day 4**: Add `logging` module & launch a safe app via `subprocess`
- [ ] **Day 5**: Practice `asyncio` (`async def`, `await`, `asyncio.gather`)
- [ ] **Days 6–7 (Milestone)**: Build OOP `CommandRouter` CLI (no AI yet) & push to GitHub

---

## Week 2: The "Brain" — LLMs & Tool Calling (JARVIS v1)
- [ ] **Day 8**: Set up free Cloud API key (Gemini or Groq) & make first LLM call
- [ ] **Day 9**: Add JARVIS system prompt & conversation history loop
- [ ] **Day 10**: Implement token streaming in terminal
- [ ] **Days 11–12**: Build Function / Tool Calling loop (`get_weather`, `get_time`, `open_app`)
- [ ] **Day 13**: Add safety guardrails (command allowlist + confirmation prompt)
- [ ] **Day 14 (Milestone)**: Refactor into OOP (`Assistant`, `ToolRegistry`) — **JARVIS v1**

---

## Week 3: "Ears & Mouth" — Real-Time Voice (JARVIS v2)
- [ ] **Day 15**: Record & play mic audio in Python (`sounddevice` + `numpy`)
- [ ] **Day 16**: Speech-to-Text (`faster-whisper` or API STT)
- [ ] **Day 17**: Text-to-Speech (`edge-tts` or local `kokoro` / `piper`)
- [ ] **Day 18**: Voice Activity Detection (`silero-vad`) for auto start/stop listening
- [ ] **Day 19**: Wake Word detection (`openwakeword` for "Hey Jarvis")
- [ ] **Days 20–21 (Milestone)**: Connect full voice loop with sentence-chunked TTS — **JARVIS v2**

---

## Week 4: Long-Term Memory & Notes RAG (JARVIS v3)
- [ ] **Day 22**: Create `sqlite3` tables (`reminders`, `user_facts`, `chat_history`)
- [ ] **Day 23**: Expose `save_fact`, `add_reminder`, `get_reminders` as LLM tools
- [ ] **Day 24**: Learn Embeddings & Cosine Similarity
- [ ] **Day 25**: Chunk a college PDF (`pypdf`) and store vectors in `chromadb`
- [ ] **Days 26–27**: Connect `search_my_notes` RAG tool to JARVIS
- [ ] **Day 28 (Milestone)**: Verify persistent memory across restarts — **JARVIS v3**

---

## Week 5: "Eyes" (Vision) & Real Integrations (JARVIS v4)
- [ ] **Day 29**: System awareness (`psutil` CPU/RAM/battery + `pyperclip` clipboard)
- [ ] **Days 30–31**: Connect 1 external API (Google Calendar, Spotify, or MCP server)
- [ ] **Day 32**: Screen Vision (`mss` screenshot → Vision LLM)
- [ ] **Day 33**: Webcam Vision (`opencv-python` snapshot on command)
- [ ] **Days 34–35 (Milestone)**: Integrate tools + vision cleanly — **JARVIS v4**

---

## Week 6: Iron Man HUD, Testing & Portfolio Polish
- [ ] **Days 36–37**: Wrap Brain in a `FastAPI` WebSocket server
- [ ] **Days 38–39**: Build simple HUD (Browser Canvas orb or `CustomTkinter` desktop widget)
- [ ] **Day 40**: Latency tuning & error handling (timeouts, empty audio, barge-in)
- [ ] **Day 41**: Write `pytest` unit tests for tools, router, and memory
- [ ] **Day 42 (Final Ship)**: Polish `README.md`, add architecture diagram & demo video

---

## Daily Log
| Date | Day | What I Built / Learned | Blockers / Notes |
| :--- | :--- | :--- | :--- |
| | Day 1 | | |
