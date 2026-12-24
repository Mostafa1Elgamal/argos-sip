import json
import hashlib
import unicodedata

from pathlib import Path
from collections import Counter


DATA_DIR = (
    Path.home()
    / "Argos-SIP-Candidate_Data"
    / "openalex"
)

INPUT_FILE = DATA_DIR / "openalex_corpus_arabic_candidates.jsonl"
REPORT_FILE = DATA_DIR / "openalex_final_validation_report.json"

def normalize_text(text):
    return " ".join(
        unicodedata.normalize("NFC", text or "").split()
    )


def duplicate_count(values):
    counter = Counter(value for value in values if value)

    return sum(
        count - 1
        for count in counter.values()
        if count > 1
    )


def distribution(records, field):
    return dict(
        Counter(
            record.get(field) or "not_reported"
            for record in records
        )
    )


def contains_arabic(text):
    return any(
        "\u0600" <= char <= "\u06ff"
        and char.isalpha()
        for char in text
    )


records = []
invalid_json_lines = 0

with INPUT_FILE.open("r", encoding="utf-8") as file:
    for line in file:
        if not line.strip():
            continue

        try:
            record = json.loads(line)

            if isinstance(record, dict):
                records.append(record)
            else:
                invalid_json_lines += 1

        except json.JSONDecodeError:
            invalid_json_lines += 1


required_fields = [
    "record_id",
    "openalex_id",
    "title",
    "abstract",
    "language",
    "category",
    "source",
    "source_url",
    "source_records",
    "rights_status",
    "validation_status",
    "license_verification_status",
    "retrieved_at",
]

report = {
    "file_name": INPUT_FILE.name,
    "file_size_bytes": INPUT_FILE.stat().st_size,
    "sha256": hashlib.sha256(
        INPUT_FILE.read_bytes()
    ).hexdigest(),

    "total_records": len(records),
    "invalid_json_lines": invalid_json_lines,

    "category_distribution": distribution(
        records, "category"
    ),

    "language_distribution": distribution(
        records, "language"
    ),

    "work_type_distribution": distribution(
        records, "work_type"
    ),

    "empty_titles": sum(
        not normalize_text(r.get("title"))
        for r in records
    ),

    "empty_abstracts": sum(
        not normalize_text(r.get("abstract"))
        for r in records
    ),

    "missing_dois": sum(
        not r.get("doi")
        for r in records
    ),

    "duplicate_record_ids": duplicate_count(
        r.get("record_id")
        for r in records
    ),

    "duplicate_openalex_ids": duplicate_count(
        r.get("openalex_id")
        for r in records
    ),

    "duplicate_dois": duplicate_count(
        (r.get("doi") or "").strip().lower()
        for r in records
    ),

    "duplicate_titles": duplicate_count(
        normalize_text(r.get("title"))
        for r in records
    ),

    "duplicate_abstracts": duplicate_count(
        normalize_text(r.get("abstract"))
        for r in records
    ),

    "abstracts_without_arabic_letters": sum(
        not contains_arabic(r.get("abstract") or "")
        for r in records
    ),

    "retracted_works": sum(
        r.get("is_retracted") is True
        for r in records
    ),

    "open_access_records": sum(
        r.get("is_open_access") is True
        for r in records
    ),

    "full_text_links": sum(
        bool(r.get("full_text_url"))
        for r in records
    ),

    "ekb_doi_prefix_records": sum(
        (r.get("doi") or "").startswith("10.21608/")
        for r in records
    ),

    "metadata_license_distribution": distribution(
        records, "metadata_license"
    ),

    "content_license_distribution": distribution(
        records, "content_license"
    ),

    "abstract_license_distribution": distribution(
        records, "abstract_license"
    ),

    "rights_status_distribution": distribution(
        records, "rights_status"
    ),

    "license_verification_distribution": distribution(
        records, "license_verification_status"
    ),

    "validation_status_distribution": distribution(
        records, "validation_status"
    ),

    "missing_required_fields": {
        field: sum(
            not r.get(field)
            for r in records
        )
        for field in required_fields
    },
}

def passes_arabic_screening(text):
    letters = [
        c for c in text if c.isalpha()
    ]

    arabic = [
        c for c in letters
        if "ARABIC" in unicodedata.name(c, "")
    ]

    ratio = len(arabic) / len(letters) if letters else 0

    return len(arabic) >= 40 and ratio >= 0.60


report["passed_arabic_screening"] = sum(
    passes_arabic_screening(r.get("abstract") or "")
    for r in records
)

report["failed_arabic_screening"] = (
    len(records) - report["passed_arabic_screening"]
)

with REPORT_FILE.open("w", encoding="utf-8") as file:
    json.dump(
        report,
        file,
        ensure_ascii=False,
        indent=2
    )


print(json.dumps(report, ensure_ascii=False, indent=2))

print("\nValidation completed.")
print("Report saved to:", REPORT_FILE)