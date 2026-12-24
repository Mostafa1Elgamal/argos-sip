import json
import csv
import unicodedata

from pathlib import Path
from collections import Counter


DATA_DIR = (
    Path.home()
    / "Argos-SIP-Candidate_Data"
    / "openalex"
)

INPUT_FILE = (
    DATA_DIR / "openalex_corpus_10000.jsonl"
)

OUTPUT_FILE = (
    DATA_DIR / "openalex_corpus_arabic_candidates.jsonl"
)

REPORT_FILE = (
    DATA_DIR / "openalex_preparation_report.json"
)

EXCLUSIONS_FILE = (
    DATA_DIR / "openalex_excluded_records.csv"
)

MIN_ARABIC_RATIO = 0.60
MIN_ARABIC_LETTERS = 40


def normalize_text(text):
    return " ".join(
        unicodedata.normalize("NFC", text or "").split()
    )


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


seen_abstracts = {}

accepted = Counter()
excluded = Counter()
titles = Counter()

total_records = 0


if (
    OUTPUT_FILE.exists()
    or REPORT_FILE.exists()
    or EXCLUSIONS_FILE.exists()
):
    raise SystemExit(
        "Output files already exist. "
        "Stopping to avoid overwriting."
    )


with (
    INPUT_FILE.open("r", encoding="utf-8") as source,
    OUTPUT_FILE.open("x", encoding="utf-8") as output,
    EXCLUSIONS_FILE.open(
        "x", encoding="utf-8-sig", newline=""
    ) as exclusions
):

    writer = csv.writer(exclusions)

    writer.writerow([
        "record_id",
        "category",
        "reason",
        "matching_record_id",
    ])

    for line in source:
        if not line.strip():
            continue

        record = json.loads(line)

        total_records += 1

        category = record["category"]
        record_id = record["record_id"]

        abstract = record.get("abstract") or ""
        normalized_abstract = normalize_text(abstract)

        arabic_count, ratio = analyze_language(abstract)

        reason = None
        matching_record_id = None

        if arabic_count == 0:
            reason = "no_arabic_letters"

        elif arabic_count < MIN_ARABIC_LETTERS:
            reason = "too_few_arabic_letters"

        elif ratio < MIN_ARABIC_RATIO:
            reason = "low_arabic_ratio"

        elif normalized_abstract in seen_abstracts:
            reason = "duplicate_abstract"

            matching_record_id = seen_abstracts[
                normalized_abstract
            ]

        if reason:
            excluded[reason] += 1

            writer.writerow([
                record_id,
                category,
                reason,
                matching_record_id,
            ])

            continue

        seen_abstracts[normalized_abstract] = record_id

        titles[
            normalize_text(record.get("title"))
        ] += 1

        record["language_screening_status"] = "passed"

        record["arabic_letter_ratio"] = round(ratio, 4)

        output.write(
            json.dumps(record, ensure_ascii=False) + "\n"
        )

        accepted[category] += 1


duplicate_titles = sum(
    count - 1
    for count in titles.values()
    if count > 1
)


report = {
    "original_file": INPUT_FILE.name,
    "output_file": OUTPUT_FILE.name,
    "original_records": total_records,
    "accepted_records": sum(accepted.values()),
    "excluded_records": sum(excluded.values()),
    "accepted_by_category": dict(accepted),
    "exclusion_reasons": dict(excluded),
    "remaining_duplicate_titles": duplicate_titles,
    "remaining_to_target": {
        "sharia": max(0, 5000 - accepted["sharia"]),
        "law": max(0, 5000 - accepted["law"]),
        "total": max(0, 10000 - sum(accepted.values())),
    },
    "minimum_arabic_ratio": MIN_ARABIC_RATIO,
    "minimum_arabic_letters": MIN_ARABIC_LETTERS,
    "rights_status": "pending",
    "topical_relevance": "pending_review",
}


with REPORT_FILE.open("x", encoding="utf-8") as file:
    json.dump(
        report,
        file,
        ensure_ascii=False,
        indent=2
    )


print(json.dumps(report, indent=2))

print("\nPreparation completed.")
print("Original dataset preserved.")
print("Filtered dataset:", OUTPUT_FILE)
print("Report:", REPORT_FILE)
print("Excluded records:", EXCLUSIONS_FILE)