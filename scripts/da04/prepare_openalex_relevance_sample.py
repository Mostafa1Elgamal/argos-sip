import csv
import json
import random
from pathlib import Path

base = Path.home() / "Argos-SIP-Candidate_Data" / "openalex"

input_file = base / "openalex_corpus_arabic_candidates.jsonl"
output_file = base / "openalex_relevance_sample.csv"

if output_file.exists():
    raise SystemExit("Sample already exists. No file overwritten.")

with input_file.open(encoding="utf-8-sig") as file:
    records = [
        json.loads(line)
        for line in file
        if line.strip()
    ]

rng = random.Random(42)
sample = []

for category in ["sharia", "law"]:
    group = [
        record for record in records
        if record.get("category") == category
    ]

    sample.extend(rng.sample(group, 20))

fields = [
    "sample_id",
    "record_id",
    "category",
    "title",
    "abstract",
    "doi",
    "relevance",
    "notes"
]

with output_file.open(
    "w", encoding="utf-8-sig", newline=""
) as file:

    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()

    for index, row in enumerate(sample, 1):
        writer.writerow({
            "sample_id": f"R{index:03d}",
            "record_id": row.get("record_id"),
            "category": row.get("category"),
            "title": row.get("title"),
            "abstract": row.get("abstract"),
            "doi": row.get("doi"),
            "relevance": "",
            "notes": ""
        })

print("Relevance sample prepared.")
print("Total corpus records:", len(records))
print("Sharia sample: 20")
print("Law sample: 20")
print("Total sample:", len(sample))
print("Output:", output_file)