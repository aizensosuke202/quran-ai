Semantic search and QA engine over the Quran and Tafsir using NLP and RAG.# QuranAI

QuranAI is a semantic search and question-answering engine over the Quran and Tafsir.
It uses modern NLP techniques (embeddings, vector search, RAG) to provide sourced and structured answers.

## Features
- Semantic search over Quran verses
- Tafsir-based grounded explanations
- Retrieval-Augmented Generation (RAG)
- FastAPI REST API with Swagger documentation

## Tech Stack
- Python
- Sentence-Transformers
- FAISS
- FastAPI
- NumPy

## Project Structure
quran-ai/
├── data/
├── src/
│ ├── ingestion/
│ ├── embedding/
│ ├── search/
│ ├── api/
│ └── utils/


## Run Locally

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn src.api.main:app --reload

## API Example
Post /ask
{
  "question": "Que dit le Coran sur la foi ?"
}

## Output

-Relevant verses

-Tafsir explanations

-Structured synthesis