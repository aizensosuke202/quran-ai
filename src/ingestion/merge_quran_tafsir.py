import json
from pathlib import Path

QURAN_PATH = Path("data/raw/quran_sample.json")
TAFSIR_PATH = Path("data/raw/tafsir_sample.json")
OUTPUT_PATH = Path("data/processed/quran_with_tafsir.json")


def load_json(path: Path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def merge_quran_and_tafsir(quran, tafsir):
    tafsir_map = {
        (t["surah"], t["ayah"]): t["tafsir"] for t in tafsir
    }

    merged = []
    for ayah in quran:
        key = (ayah["surah"], ayah["ayah"])
        merged.append({
            "id": f"{ayah['surah']}:{ayah['ayah']}",
            "surah": ayah["surah"],
            "ayah": ayah["ayah"],
            "text": ayah["text"],
            "tafsir": tafsir_map.get(key, "")
        })

    return merged


if __name__ == "__main__":
    quran = load_json(QURAN_PATH)
    tafsir = load_json(TAFSIR_PATH)

    merged = merge_quran_and_tafsir(quran, tafsir)

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        json.dump(merged, f, ensure_ascii=False, indent=2)

    print(f"Merged data saved to {OUTPUT_PATH}")
