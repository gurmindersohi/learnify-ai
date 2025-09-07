Getting Started (MVP Demo)

Prerequisites
- Python 3.9+

Backend (FastAPI)
1) Create a virtualenv and install deps
   - python -m venv .venv
   - source .venv/bin/activate
   - pip install -r backend/requirements.txt
1.1) Create a .env file (optional, recommended)
    - cp .env.example .env
    - Edit .env to set LLM provider/model and API key
2) Run the API
   - uvicorn backend.app.main:app --reload --host 127.0.0.1 --port 8000

Endpoints
- GET http://127.0.0.1:8000/health
- GET http://127.0.0.1:8000/courses
- GET http://127.0.0.1:8000/questions?course_id=java&limit=5
- POST http://127.0.0.1:8000/sessions (JSON: {"user_id":"demo","course_id":"java","mode":"test","total":3})
- POST http://127.0.0.1:8000/sessions/attempt (JSON: {"session_id":"...","question_id":"q1","answer":"b"})
- GET http://127.0.0.1:8000/flashcards/due?user_id=demo&course_id=java
- POST http://127.0.0.1:8000/upload/pdf (multipart/form-data, field: file)
  - Returns: { doc_id, title, pages, chars, preview }
 - POST http://127.0.0.1:8000/documents/{doc_id}/summary (uses LangChain + ChatGPT)
   - Body: none; Query: optional `bullets`
   - Returns: { doc_id, summary }
 - GET  http://127.0.0.1:8000/llm/status (check provider, model, enabled, configured)

Frontend (Minimal Web UI)
1) Serve the static page
   - cd web
   - python -m http.server 8001
2) Open the UI
   - http://127.0.0.1:8001

Notes
- CORS is open for local development.
- Data is in-memory and resets on restart.
- Seed data includes a Java course with a few questions and flashcards.
- PDF upload uses `pypdf` to extract text. Install deps from `backend/requirements.txt`.
- LLM (LangChain) uses Groq only:
  - export GROQ_API_KEY=your_groq_key
  - export LLM_PROVIDER=groq
  - export LLM_MODEL=mixtral-8x7b-32768 (alternatives: llama3-70b-8192, groq/llama-3.1-70b-versatile)
  - export LLM_ENABLED=1

Web UI
- After uploading a PDF, click "Summarize with LLM" to generate a concise summary. If disabled or not configured, you'll see an error message.
 - If you see an error about a missing provider or package, reinstall deps and verify env:
   - pip install -r backend/requirements.txt
   - curl http://127.0.0.1:8000/llm/status

Architecture
- Schemas: `backend/app/schemas/*` (Pydantic request/response types)
- Models: `backend/app/models/domain.py` (internal dataclasses)
- Repositories: `backend/app/repositories/*` (data access, in-memory DB)
- Services: `backend/app/services/*` (business logic)
- Routes: `backend/app/api/routes/*` (FastAPI endpoints)
- DI: `backend/app/deps.py` (wire services into routes)
