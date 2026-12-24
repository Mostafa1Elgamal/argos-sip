
import argparse
import hashlib
import json
import shutil
import urllib.request
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

import pyarrow.parquet as pq


SOURCE_URL = (
    "https://huggingface.co/datasets/"
    "Sukuna404/egyptian_laws_dataset"
)

REFERENCE_COMMIT = (
    "1c6b810d1cec03044c53634da63a51f0eb2fc7b3"
)

FILE_NAME = "train-00000-of-00001.parquet"

DOWNLOAD_URL = (
    f"{SOURCE_URL}/resolve/"
    f"{REFERENCE_COMMIT}/data/{FILE_NAME}"
)

EXPECTED_SHA256 = (
    "f515981169f1802f282a0e24000a937b6e"
    "bd35ff105f3555b4d693dc11c83bc1"
)

EXPECTED_RECORDS = 479

EXPECTED_COLUMNS = [
    "law_name",
    "text",
    "tokens",
    "__index_level_0__",
]

OUTPUT_DIR = (
    Path.home()
    / "Argos-SIP-Candidate_Data"
    / "egyptian_laws"
)

REPORT_FILE = (
    OUTPUT_DIR
    / "egyptian_laws_validation_report.json"
)


def calculate_sha256(path):
    with path.open("rb") as file:
        return hashlib.file_digest(file, "sha256").hexdigest()


def download_dataset():
    confirmation = input(
        "Confirm acquisition permission (YES): "
    ).strip()

    if confirmation != "YES":
        raise SystemExit("Download cancelled.")

    destination = OUTPUT_DIR / FILE_NAME
    temporary = OUTPUT_DIR / (FILE_NAME + ".part")

    if destination.exists():
        if calculate_sha256(destination) == EXPECTED_SHA256:
            print("Verified file already exists.")
            return destination

        raise SystemExit(
            "Existing file differs from reference. "
            "No file was overwritten."
        )

    print("Downloading Egyptian laws dataset...")

    try:
        with urllib.request.urlopen(
            DOWNLOAD_URL, timeout=120
        ) as response:
            with temporary.open("wb") as file:
                shutil.copyfileobj(response, file)

        if calculate_sha256(temporary) != EXPECTED_SHA256:
            raise ValueError("Downloaded checksum mismatch.")

        temporary.replace(destination)

    finally:
        temporary.unlink(missing_ok=True)

    return destination


def validate_dataset(path, acquisition_mode):
    table = pq.read_table(path)
    columns = table.column_names

    if columns != EXPECTED_COLUMNS:
        raise ValueError(f"Unexpected columns: {columns}")

    rows = table.to_pylist()

    names = [row["law_name"] for row in rows]
    texts = [row["text"] for row in rows]
    ids = [row["__index_level_0__"] for row in rows]

    empty_names = sum(
        not isinstance(name, str) or not name.strip()
        for name in names
    )

    empty_texts = sum(
        not isinstance(text, str) or not text.strip()
        for text in texts
    )

    empty_ids = sum(value is None for value in ids)

    duplicate_names = len(names) - len(set(names))
    duplicate_ids = len(ids) - len(set(ids))
    duplicate_texts = len(texts) - len(set(texts))

    duplicate_text_groups = sum(
        count > 1
        for count in Counter(texts).values()
    )

    token_matches = 0
    token_mismatches = 0
    invalid_tokens = 0

    for row in rows:
        tokens = row["tokens"]
        text = row["text"]

        if (
            not isinstance(tokens, int)
            or tokens <= 0
            or not isinstance(text, str)
        ):
            invalid_tokens += 1
            continue

        if tokens == len(text.split()):
            token_matches += 1
        else:
            token_mismatches += 1

    sha256 = calculate_sha256(path)

    structural_passed = (
        len(rows) == EXPECTED_RECORDS
        and empty_names == 0
        and empty_texts == 0
        and empty_ids == 0
        and duplicate_ids == 0
        and invalid_tokens == 0
    )

    report = {
        "source": "Sukuna404/egyptian_laws_dataset",
        "source_url": SOURCE_URL,
        "reference_commit": REFERENCE_COMMIT,
        "download_url": DOWNLOAD_URL,
        "acquisition_mode": acquisition_mode,
        "reviewed_at": datetime.now(timezone.utc).isoformat(),
        "file_name": path.name,
        "format": "Parquet",
        "file_size_bytes": path.stat().st_size,
        "sha256": sha256,
        "reference_sha256": EXPECTED_SHA256,
        "matches_reference_file": sha256 == EXPECTED_SHA256,
        "expected_records": EXPECTED_RECORDS,
        "total_records": len(rows),
        "total_columns": len(columns),
        "columns": columns,
        "column_types": {
            field.name: str(field.type)
            for field in table.schema
        },
        "empty_law_names": empty_names,
        "empty_law_texts": empty_texts,
        "empty_ids": empty_ids,
        "duplicate_ids": duplicate_ids,
        "duplicate_law_names": duplicate_names,
        "unique_texts": len(set(texts)),
        "duplicate_texts": duplicate_texts,
        "duplicate_text_groups": duplicate_text_groups,
        "token_count_matches": token_matches,
        "token_count_mismatches": token_mismatches,
        "invalid_token_values": invalid_tokens,
        "token_count_method": "Whitespace word count comparison",
        "token_definition_status": "unverified",
        "structural_validation": (
            "passed" if structural_passed else "failed"
        ),
        "deduplication_status": "pending review",
        "declared_dataset_license": "MIT",
        "upstream_rights_status": "unresolved",
        "official_source_verification": "pending",
        "legal_currency_verification": "pending",
        "production_ingestion": "not_approved",
    }

    with REPORT_FILE.open("w", encoding="utf-8") as file:
        json.dump(
            report,
            file,
            ensure_ascii=False,
            indent=2,
        )

    print("\nEgyptian laws validation summary")
    print("-" * 40)
    print("Total records:", len(rows))
    print("Total columns:", len(columns))
    print("Empty law names:", empty_names)
    print("Empty law texts:", empty_texts)
    print("Duplicate IDs:", duplicate_ids)
    print("Duplicate law names:", duplicate_names)
    print("Unique texts:", len(set(texts)))
    print("Duplicate texts:", duplicate_texts)
    print("Duplicate text groups:", duplicate_text_groups)
    print("Token count matches:", token_matches)
    print("Token count mismatches:", token_mismatches)
    print("Matches reference:", sha256 == EXPECTED_SHA256)
    print("Structural validation:", report["structural_validation"])
    print("Upstream rights: unresolved")
    print("Official versions: pending verification")
    print("\nReport saved to:", REPORT_FILE)

    if not structural_passed or sha256 != EXPECTED_SHA256:
        raise SystemExit(1)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--download",
        action="store_true",
    )
    args = parser.parse_args()

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    if args.download:
        path = download_dataset()
        acquisition_mode = "pinned_remote_download"
    else:
        raw_path = input(
            "Enter the path of the existing Parquet file: "
        ).strip().strip('"')

        path = Path(raw_path).expanduser()
        acquisition_mode = "existing_local_file"

    if not path.is_file():
        raise SystemExit("Dataset file not found.")

    validate_dataset(path, acquisition_mode)


if __name__ == "__main__":
    main()
