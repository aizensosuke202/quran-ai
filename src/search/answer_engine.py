from src.search.semantic_search import SemanticSearchEngine
import json
from pathlib import Path

TAFSIR_DATA_PATH = Path("data/processed/quran_with_tafsir.json")


class AnswerEngine:
    def __init__(self):
        self.search_engine = SemanticSearchEngine()
        self.tafsir_data = self._load_tafsir()

    def _load_tafsir(self):
        with open(TAFSIR_DATA_PATH, "r", encoding="utf-8") as f:
            return json.load(f)

    def _get_tafsir(self, surah, ayah):
        for item in self.tafsir_data:
            if item["surah"] == surah and item["ayah"] == ayah:
                return item["tafsir"]
        return ""

    def answer(self, question: str):
        results = self.search_engine.search(question)

        verses = []
        tafsir_texts = []

        for r in results:
            verses.append(f"[{r['id']}] {r['text']}")
            tafsir = self._get_tafsir(r["surah"], r["ayah"])
            if tafsir:
                tafsir_texts.append(tafsir)

        response = {
            "question": question,
            "verses": verses,
            "tafsir_summary": tafsir_texts,
            "synthesis": self._synthesize(tafsir_texts)
        }

        return response

    def _synthesize(self, tafsir_texts):
        if not tafsir_texts:
            return "Aucune explication disponible."
        return " ".join(tafsir_texts)


if __name__ == "__main__":
    engine = AnswerEngine()

    q = "Que dit le Coran sur la foi ?"
    answer = engine.answer(q)

    print("\nQUESTION:")
    print(answer["question"])

    print("\nVERSETS:")
    for v in answer["verses"]:
        print("-", v)

    print("\nTAFSIR:")
    for t in answer["tafsir_summary"]:
        print("-", t)

    print("\nSYNTHÈSE:")
    print(answer["synthesis"])
