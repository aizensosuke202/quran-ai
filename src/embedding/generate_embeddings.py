import json
from pathlib import Path
from sentence_transformers import SentenceTransformer
import numpy as np

PROCESSED_DATA_PATH = Path("data/processed/quran_documents.json")
EMBEDDINGS_PATH = Path("data/processed/quran_embeddings.npy")
METADATA_PATH = Path("data/processed/quran_metadata.json")

MODEL_NAME = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"


def load_documents(path: Path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def generate_embeddings(documents, model):
    texts = [doc["content"] for doc in documents]
    embeddings = model.encode(texts, show_progress_bar=True)
    return embeddings


def save_embeddings(embeddings, path: Path):
    path.parent.mkdir(parents=True, exist_ok=True)
    np.save(path, embeddings)


def save_metadata(documents, path: Path):
    metadata = [
        {
            "id": doc["id"],
            "surah": doc["surah"],
            "ayah": doc["ayah"]
        }
        for doc in documents
    ]

    with open(path, "w", encoding="utf-8") as f:
        json.dump(metadata, f, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    print("Loading documents...")
    documents = load_documents(PROCESSED_DATA_PATH)

    print("Loading embedding model...")
    model = SentenceTransformer(MODEL_NAME)

    print("Generating embeddings...")
    embeddings = generate_embeddings(documents, model)

    print("Saving embeddings and metadata...")
    save_embeddings(embeddings, EMBEDDINGS_PATH)
    save_metadata(documents, METADATA_PATH)

    print(f"Embeddings saved to {EMBEDDINGS_PATH}")
