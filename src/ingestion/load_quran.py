import json
from pathlib import Path

RAW_DATA_PATH = Path("data/raw/quran_sample.json")
PROCESSED_DATA_PATH = Path("data/processed/quran_documents.json")


def load_raw_quran(path: Path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def process_ayahs(raw_ayahs):
    documents = []

    for ayah in raw_ayahs:
        doc = {
            "id": f"{ayah['surah']}:{ayah['ayah']}",
            "surah": ayah["surah"],
            "ayah": ayah["ayah"],
            "content": ayah["text"]
        }
        documents.append(doc)

    return documents


def save_documents(documents, path: Path):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(documents, f, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    raw_ayahs = load_raw_quran(RAW_DATA_PATH)
    documents = process_ayahs(raw_ayahs)
    save_documents(documents, PROCESSED_DATA_PATH)

    print(f"Saved {len(documents)} documents to {PROCESSED_DATA_PATH}")
