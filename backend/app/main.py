from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .api.routes import health, courses, questions, sessions, flashcards, upload, llm

app = FastAPI(title="Learnify AI MVP API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router)
app.include_router(courses.router)
app.include_router(questions.router)
app.include_router(sessions.router)
app.include_router(flashcards.router)
app.include_router(upload.router)
app.include_router(llm.router)


@app.get("/")
def root():
    return {"name": "Learnify AI MVP API", "status": "ok"}
