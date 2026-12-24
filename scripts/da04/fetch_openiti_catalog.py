
import argparse
import csv
import hashlib
import json
import shutil
import urllib.request
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path


SOURCE_URL = "https://openiti.org/"

RELEASE_URL = "https://zenodo.org/records/17767721"

RELEASE_DOI = "10.5281/zenodo.17767721"

RELEASE_VERSION = "2025.1.9"

FILE_NAME = "OpenITI_metadata_2025-1-9.tsv"

DOWNLOAD_URL = (
    f"{RELEASE_URL}/files/{FILE_NAME}?download=1"
)

EXPECTED_MD5 = "cb2226f64264efa964df9ef659d40199"

EXPECTED_SHA256 = (
    "10a025fcfc1bf96d218096f0dfe1d9416"
    "f9ff277f092c42622cb012cc4da2a61"
)

EXPECTED_RECORDS = 14107

EXPECTED_COLUMNS = [
    "version_uri",
    "language",
    "subcorpus",
    "uncorrected_OCR",
    "date",
    "author_ar",
    "author_lat",
    "book",
    "title_ar",
    "title_lat",
    "ed_info",
    "id",
    "status",
    "tok_length",
    "char_length",
    "local_path",
    "tags",
    "author_from_uri",
    "author_lat_shuhra",
    "author_lat_full_name",
    "city_ar",
    "city_lat",
    "institution_ar",
    "institution_lat",
    "shelfmark",
    "catalog_ref",
    "parts",
]

OUTPUT_DIR = (
    Path.home()
    / "Argos-SIP-Candidate_Data"
    / "openiti"
)

REPORT_FILE = (
    OUTPUT_DIR
    / "openiti_catalog_validation_report.json"
)


def calculate_hash(path, algorithm):
    with path.open("rb") as file:
        return hashlib.file_digest(file, algorithm).hexdigest()


def download_catalog():
    destination = OUTPUT_DIR / FILE_NAME
    temporary = OUTPUT_DIR / (FILE_NAME + ".part")

    if destination.exists():
        if calculate_hash(destination, "sha256") == EXPECTED_SHA256:
            print("Verified catalog already exists.")
            return destination, "cached_verified_file"

        raise SystemExit(
            "Existing file differs from reference. "
            "No file was overwritten."
        )

    print("Downloading official OpenITI metadata catalog...")

    request = urllib.request.Request(
        DOWNLOAD_URL,
        headers={"User-Agent": "Argos-SIP-DA04"}
    )

    try:
        with urllib.request.urlopen(
            request, timeout=120
        ) as response:
            with temporary.open("wb") as file:
                shutil.copyfileobj(response, file)

        if calculate_hash(temporary, "md5") != EXPECTED_MD5:
            raise ValueError("Official MD5 checksum mismatch.")

        if calculate_hash(temporary, "sha256") != EXPECTED_SHA256:
            raise ValueError("Reference SHA-256 mismatch.")

        temporary.replace(destination)

    finally:
        temporary.unlink(missing_ok=True)

    return destination, "official_remote_download"


def validate_catalog(path, acquisition_mode):
    with path.open(
        encoding="utf-8-sig", newline=""
    ) as file:
        reader = csv.DictReader(file, delimiter="\t")
        columns = reader.fieldnames or []

        if columns != EXPECTED_COLUMNS:
            raise ValueError("Unexpected catalog columns.")

        all_rows = list(reader)

    invalid_rows = sum(
        None in row or any(
            value is None for value in row.values()
        )
        for row in all_rows
    )

    rows = [
        row for row in all_rows
        if None not in row
        and all(
            value is not None
            for value in row.values()
        )
    ]

    def missing(field, records):
        return sum(
            not row[field].strip()
            for row in records
        )

    versions = [
        row["version_uri"].strip()
        for row in rows
        if row["version_uri"].strip()
    ]

    books = {
        row["book"].strip()
        for row in rows
        if row["book"].strip()
    }

    arabic_rows = [
        row for row in rows
        if row["language"] == "ara"
    ]

    arabic_books = {
        row["book"].strip()
        for row in arabic_rows
        if row["book"].strip()
    }

    language_counts = Counter(
        row["language"] for row in rows
    )

    status_counts = Counter(
        row["status"] for row in rows
    )

    duplicate_versions = (
        len(versions) - len(set(versions))
    )

    invalid_dates = sum(
        bool(row["date"].strip())
        and not row["date"].strip().isdigit()
        for row in rows
    )

    invalid_lengths = sum(
        not row["tok_length"].isdigit()
        or not row["char_length"].isdigit()
        for row in rows
    )

    md5 = calculate_hash(path, "md5")
    sha256 = calculate_hash(path, "sha256")

    structural_passed = (
        len(all_rows) == EXPECTED_RECORDS
        and invalid_rows == 0
        and duplicate_versions == 0
        and missing("version_uri", rows) == 0
        and invalid_dates == 0
        and invalid_lengths == 0
    )

    report = {
        "source": "OpenITI",
        "source_url": SOURCE_URL,
        "release_url": RELEASE_URL,
        "release_doi": RELEASE_DOI,
        "release_version": RELEASE_VERSION,
        "download_url": DOWNLOAD_URL,
        "acquisition_mode": acquisition_mode,
        "reviewed_at": datetime.now(timezone.utc).isoformat(),
        "file_name": path.name,
        "format": "TSV",
        "encoding": "UTF-8",
        "file_size_bytes": path.stat().st_size,
        "md5": md5,
        "official_md5_match": md5 == EXPECTED_MD5,
        "sha256": sha256,
        "matches_reference_file": sha256 == EXPECTED_SHA256,
        "total_records": len(all_rows),
        "total_columns": len(columns),
        "columns": columns,
        "invalid_rows": invalid_rows,
        "unique_version_uris": len(set(versions)),
        "duplicate_version_uris": duplicate_versions,
        "missing_version_uris": missing(
            "version_uri", rows
        ),
        "unique_nonempty_book_uris": len(books),
        "missing_book_uris": missing("book", rows),
        "arabic_only_records": len(arabic_rows),
        "arabic_unique_nonempty_book_uris": len(arabic_books),
        "language_distribution": dict(language_counts),
        "status_distribution": dict(status_counts),
        "missing_arabic_authors": missing("author_ar", rows),
        "missing_arabic_titles": missing("title_ar", rows),
        "missing_dates": missing("date", rows),
        "invalid_date_formats": invalid_dates,
        "invalid_length_values": invalid_lengths,
        "arabic_subset_missing_fields": {
            field: missing(field, arabic_rows)
            for field in [
                "author_ar",
                "title_ar",
                "date",
                "book",
            ]
        },
        "date_interpretation": (
            "Original catalog date; "
            "not independently verified author death year"
        ),
        "declared_corpus_license": "CC BY-NC-SA 4.0",
        "metadata_specific_rights": "pending verification",
        "upstream_text_rights": "item-level review required",
        "structural_validation": (
            "passed" if structural_passed else "failed"
        ),
        "production_ingestion": "not_approved",
    }

    with REPORT_FILE.open("w", encoding="utf-8") as file:
        json.dump(
            report,
            file,
            ensure_ascii=False,
            indent=2,
        )

    print("\nOpenITI catalog validation summary")
    print("-" * 40)
    print("Total records:", len(all_rows))
    print("Total columns:", len(columns))
    print("Unique versions:", len(set(versions)))
    print("Unique books:", len(books))
    print("Arabic-only records:", len(arabic_rows))
    print("Arabic unique books:", len(arabic_books))
    print("Duplicate versions:", duplicate_versions)
    print("Invalid rows:", invalid_rows)
    print("Missing book URIs:", missing("book", rows))
    print("Primary versions:", status_counts["pri"])
    print("Secondary versions:", status_counts["sec"])
    print("Official MD5 match:", md5 == EXPECTED_MD5)
    print("Matches reference:", sha256 == EXPECTED_SHA256)
    print("Structural validation:", report["structural_validation"])
    print("Metadata-specific rights: pending")
    print("\nReport saved to:", REPORT_FILE)

    if (
        not structural_passed
        or md5 != EXPECTED_MD5
        or sha256 != EXPECTED_SHA256
    ):
        raise SystemExit(1)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--local",
        action="store_true"
    )
    args = parser.parse_args()

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    if args.local:
        raw_path = input(
            "Enter existing OpenITI catalog path: "
        ).strip().strip('"')

        path = Path(raw_path).expanduser()
        acquisition_mode = "existing_local_file"
    else:
        path, acquisition_mode = download_catalog()

    if not path.is_file():
        raise SystemExit("Catalog file not found.")

    validate_catalog(path, acquisition_mode)


if __name__ == "__main__":
    main()
