
import csv
import json
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path


BASE_DIR = (
    Path.home()
    / "Argos-SIP-Candidate_Data"
    / "openalex"
)

INPUT_FILE = (
    BASE_DIR
    / "openalex_relevance_sample.csv"
)

REPORT_FILE = (
    BASE_DIR
    / "openalex_relevance_report.json"
)

VALID_LABELS = [
    "relevant",
    "partially_relevant",
    "irrelevant",
    "unclear",
]

with INPUT_FILE.open(
    encoding="utf-8-sig",
    newline=""
) as file:
    records = list(csv.DictReader(file))

if len(records) != 40:
    raise SystemExit(
        f"Expected 40 records, found {len(records)}."
    )

categories = Counter(
    row["category"] for row in records
)

if categories != Counter({"sharia": 20, "law": 20}):
    raise SystemExit("Unexpected category distribution.")

ids = [row["record_id"] for row in records]

if not all(ids) or len(set(ids)) != 40:
    raise SystemExit("Missing or duplicate record IDs.")

for record in records:
    record["relevance"] = (
        record.get("relevance") or ""
    ).strip().lower()

invalid_records = [
    record["sample_id"]
    for record in records
    if record["relevance"] not in VALID_LABELS
]

if invalid_records:
    print("Incomplete or invalid evaluations:")

    for sample_id in invalid_records:
        print(sample_id)

    raise SystemExit(
        "Complete all evaluations before continuing."
    )

overall = Counter(
    record["relevance"]
    for record in records
)

category_results = {}

for category in ["sharia", "law"]:
    subset = [
        record for record in records
        if record["category"] == category
    ]

    counts = Counter(
        record["relevance"]
        for record in subset
    )

    category_results[category] = {
        "sample_size": len(subset),
        **{
            label: counts[label]
            for label in VALID_LABELS
        },
        "relevance_percentage": round(
            counts["relevant"] / len(subset) * 100, 2
        ),
    }

report = {
    "source": "OpenAlex",
    "reviewed_at": datetime.now(
        timezone.utc
    ).isoformat(),
    "review_type": "ai_assisted_topical_relevance_pilot",
    "corpus_size": 10000,
    "sample_size": 40,
    "sample_percentage": 0.4,
    "sampling_method": "Stratified random sample",
    "random_seed": 42,
    "category_results": category_results,
    "overall_results": {
        label: overall[label]
        for label in VALID_LABELS
    },
    "relevance_percentage": round(
        overall["relevant"] / 40 * 100, 2
    ),
    "relevant_or_partially_relevant_percentage": round(
        (
            overall["relevant"]
            + overall["partially_relevant"]
        ) / 40 * 100, 2
    ),
    "evaluation_status": "completed_for_sample",
    "full_corpus_relevance": "not_established",
    "content_rights_status": "pending",
    "production_ingestion": "not_approved",
}

with REPORT_FILE.open(
    "w",
    encoding="utf-8"
) as file:
    json.dump(
        report,
        file,
        ensure_ascii=False,
        indent=2
    )

print("Relevance review summary")
print("-" * 40)

for label in VALID_LABELS:
    print(f"{label}: {overall[label]}")

print(
    "Relevance percentage:",
    report["relevance_percentage"]
)

print(
    "Relevant or partially relevant percentage:",
    report["relevant_or_partially_relevant_percentage"]
)

print("Report saved to:", REPORT_FILE)
