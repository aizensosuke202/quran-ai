import json
from pathlib import Path
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer

EMBEDDINGS_PATH = Path("data/processed/quran_embeddings.npy")
METADATA_PATH = Path("data/processed/quran_metadata.json")
DOCUMENTS_PATH = Path("data/processed/quran_documents.json")

MODEL_NAME = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"


class SemanticSearchEngine:
    def __init__(self):
        self.model = SentenceTransformer(MODEL_NAME)
        self.embeddings = np.load(EMBEDDINGS_PATH)
        self.index = self._build_index(self.embeddings)
        self.metadata = self._load_json(METADATA_PATH)
        self.documents = self._load_json(DOCUMENTS_PATH)

    def _build_index(self, embeddings):
        dimension = embeddings.shape[1]
        index = faiss.IndexFlatL2(dimension)
        index.add(embeddings)
        return index

    def _load_json(self, path: Path):
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)

    def search(self, query: str, top_k: int = 3):
        query_embedding = self.model.encode([query])
        distances, indices = self.index.search(query_embedding, top_k)

        results = []
        for idx in indices[0]:
            result = {
                "id": self.documents[idx]["id"],
                "surah": self.documents[idx]["surah"],
                "ayah": self.documents[idx]["ayah"],
                "text": self.documents[idx]["content"]
            }
            results.append(result)

        return results


if __name__ == "__main__":
    engine = SemanticSearchEngine()

    question = "Parle-moi de la foi"
    results = engine.search(question)

    for r in results:
        print(f"{r['id']} → {r['text']}")
