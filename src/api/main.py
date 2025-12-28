from fastapi import FastAPI
from pydantic import BaseModel
from src.search.answer_engine import AnswerEngine

app = FastAPI(
    title="QuranAI",
    description="Semantic QA engine over the Quran and Tafsir",
    version="1.0.0"
)

engine = AnswerEngine()


class QuestionRequest(BaseModel):
    question: str


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/ask")
def ask(request: QuestionRequest):
    return engine.answer(request.question)
