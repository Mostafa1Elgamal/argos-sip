import json
import unicodedata

from pathlib import Path
from collections import Counter


DATA_DIR = (
    Path.home()
    / "Argos-SIP-Candidate_Data"
    / "openalex"
)

INPUT_FILE = DATA_DIR / "openalex_corpus_10000.jsonl"

REPORT_FILE = (
    DATA_DIR / "openalex_language_report.json"
)

MIN_ARABIC_RATIO = 0.60
MIN_ARABIC_LETTERS = 40


def analyze_language(text):
    letters = [
        char for char in text
        if char.isalpha()
    ]

    arabic_letters = [
        char for char in letters
        if "ARABIC" in unicodedata.name(char, "")
    ]

    ratio = (
        len(arabic_letters) / len(letters)
        if letters else 0
    )

    return len(arabic_letters), ratio


overall = Counter()

by_category = {
    "sharia": Counter(),
    "law": Counter(),
}


with INPUT_FILE.open("r", encoding="utf-8") as file:

    for line in file:
        if not line.strip():
            continue

        record = json.loads(line)

        category = record["category"]
        abstract = record.get("abstract") or ""

        arabic_count, ratio = analyze_language(abstract)

        if arabic_count == 0:
            status = "no_arabic_letters"

        elif arabic_count < MIN_ARABIC_LETTERS:
            status = "too_few_arabic_letters"

        elif ratio < MIN_ARABIC_RATIO:
            status = "low_arabic_ratio"

        else:
            status = "passed_language_screening"

        overall[status] += 1

        by_category.setdefault(
            category, Counter()
        )[status] += 1


report = {
    "minimum_arabic_ratio": MIN_ARABIC_RATIO,
    "minimum_arabic_letters": MIN_ARABIC_LETTERS,
    "total_records": sum(overall.values()),
    "overall_results": dict(overall),
    "results_by_category": {
        category: dict(counts)
        for category, counts in by_category.items()
    },
    "passed_records": overall[
        "passed_language_screening"
    ],
    "records_requiring_review": (
        sum(overall.values())
        - overall["passed_language_screening"]
    ),
}


with REPORT_FILE.open("w", encoding="utf-8") as file:
    json.dump(
        report,
        file,
        ensure_ascii=False,
        indent=2
    )


print(json.dumps(report, indent=2))

print("\nLanguage audit completed.")
print("Report saved to:", REPORT_FILE)