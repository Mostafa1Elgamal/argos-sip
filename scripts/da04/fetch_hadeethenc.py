import csv
import io
import json
import re
import hashlib
import zipfile

from pathlib import Path
from collections import Counter
from datetime import datetime, timezone
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError


SOURCE_URL = "https://hadeethenc.com/ar/"

DOWNLOAD_URL = (
    "https://hadeethenc.com/ar/browse/download/ar/csv"
)

TERMS_URL = SOURCE_URL

DATA_DIR = (
    Path.home()
    / "Argos-SIP-Candidate_Data"
    / "hadith"
    / "hadeethenc"
)

REPORT_FILE = (
    DATA_DIR / "hadeethenc_validation_report.json"
)

REFERENCE_SHA256 = (
    "81d58b15f67efe56a8e12dd274953019ad"
    "643e13b28500978c33bd6ecdcfed74"
)

EXPECTED_FIELDS = [
    "id",
    "title",
    "hadith_text",
    "explanation",
    "word_meanings",
    "benefits",
    "grade",
    "takhrij",
    "link",
]

MAX_FILE_SIZE = 50 * 1024 * 1024

csv.field_size_limit(10 * 1024 * 1024)


def download_file():

    request = Request(
        DOWNLOAD_URL,
        headers={
            "User-Agent": "Argos-SIP Research/1.0"
        },
        method="GET",
    )

    with urlopen(request, timeout=120) as response:
        raw_data = response.read(MAX_FILE_SIZE + 1)

    if len(raw_data) > MAX_FILE_SIZE:
        raise ValueError("Download exceeds size limit.")

    return raw_data


def get_csv_data(raw_data):

    if zipfile.is_zipfile(io.BytesIO(raw_data)):

        with zipfile.ZipFile(
            io.BytesIO(raw_data)
        ) as archive:

            csv_files = [
                item for item in archive.infolist()
                if item.filename.lower().endswith(".csv")
                and not item.is_dir()
            ]

            if len(csv_files) != 1:
                raise ValueError(
                    "Unexpected CSV archive structure."
                )

            if csv_files[0].file_size > MAX_FILE_SIZE:
                raise ValueError("CSV exceeds size limit.")

            return archive.read(csv_files[0]), "ZIP"

    return raw_data, "CSV"


def validate_csv(raw_data):

    content = raw_data.decode("utf-8-sig")

    reader = csv.reader(
        io.StringIO(content, newline="")
    )

    metadata_row = next(reader, [])

    metadata = "\n".join(metadata_row)

    if (
        "HadeethEnc" not in metadata
        and "hadeethenc.com" not in metadata.lower()
    ):
        raise ValueError(
            "Source metadata was not found."
        )

    fields = next(reader, [])

    if fields != EXPECTED_FIELDS:
        raise ValueError("Unexpected CSV fields.")

    version_match = re.search(
        r"\(v(\d+(?:\.\d+)+)\)",
        metadata
    )

    version = (
        version_match.group(1)
        if version_match else None
    )

    update_match = re.search(
        r"Last update:\s*(.+)",
        metadata
    )

    last_update = (
        update_match.group(1).strip()
        if update_match else None
    )

    ids = []
    total_records = 0
    invalid_rows = 0
    empty_ids = 0
    empty_hadith_texts = 0

    missing_fields = Counter()

    for row in reader:

        if not row or not any(row):
            continue

        total_records += 1

        if len(row) != len(EXPECTED_FIELDS):
            invalid_rows += 1
            continue

        record = dict(zip(fields, row))

        record_id = record["id"].strip()

        if not record_id:
            empty_ids += 1
        else:
            ids.append(record_id)

        if not record["hadith_text"].strip():
            empty_hadith_texts += 1

        for field in fields:

            if not record[field].strip():
                missing_fields[field] += 1

    duplicate_ids = sum(
        count - 1
        for count in Counter(ids).values()
        if count > 1
    )

    file_sha256 = hashlib.sha256(
        raw_data
    ).hexdigest()

    passed = (
        total_records > 0
        and invalid_rows == 0
        and empty_ids == 0
        and duplicate_ids == 0
        and empty_hadith_texts == 0
        and version is not None
    )

    return {
        "source": "HadeethEnc",
        "source_url": SOURCE_URL,
        "download_url": DOWNLOAD_URL,
        "terms_url": TERMS_URL,
        "language": "Arabic",
        "format": "CSV",
        "encoding": "UTF-8",
        "version": version,
        "last_update": last_update,
        "retrieved_at": datetime.now(
            timezone.utc
        ).isoformat(),
        "file_size_bytes": len(raw_data),
        "total_records": total_records,
        "total_columns": len(fields),
        "available_fields": fields,
        "invalid_rows": invalid_rows,
        "empty_ids": empty_ids,
        "duplicate_ids": duplicate_ids,
        "empty_hadith_texts": empty_hadith_texts,
        "missing_fields": dict(missing_fields),
        "source_metadata_present": True,
        "sha256": file_sha256,
        "matches_existing_file": (
            file_sha256 == REFERENCE_SHA256
        ),
        "structural_validation": (
            "passed" if passed else "failed"
        ),
        "license": "Publisher-specific terms of use",
        "rights_status": "pending_review",
        "production_ingestion": "not_approved",
    }


def save_original(path, data):

    if path.exists():

        if path.read_bytes() != data:
            raise ValueError(
                "Existing file differs. Not overwriting."
            )

    else:
        path.write_bytes(data)


def main():

    print("HadeethEnc Arabic Dataset Download")
    print("Terms and policies:", TERMS_URL)

    consent = input(
        "Have you read and accepted the terms? (yes/no): "
    ).strip().lower()

    if consent != "yes":
        print("Download cancelled.")
        return

    print("\nDownloading Arabic CSV dataset...")

    try:

        downloaded_data = download_file()

        csv_data, download_format = get_csv_data(
            downloaded_data
        )

        report = validate_csv(csv_data)

        report["download_format"] = download_format

        print(json.dumps(report, indent=2))

        if report["structural_validation"] != "passed":
            print("Validation failed.")
            return

        DATA_DIR.mkdir(parents=True, exist_ok=True)

        version = report["version"]

        output_file = (
            DATA_DIR / f"HadeethEnc.com_ar-v{version}.csv"
        )

        save_original(output_file, csv_data)

        if download_format == "ZIP":

            archive_file = (
                DATA_DIR / f"HadeethEnc.com_ar-v{version}.zip"
            )

            save_original(
                archive_file,
                downloaded_data
            )

        report["file_name"] = output_file.name

        with REPORT_FILE.open(
            "w", encoding="utf-8"
        ) as file:

            json.dump(
                report,
                file,
                ensure_ascii=False,
                indent=2
            )

        print("\nDownload completed successfully.")
        print("Original content preserved.")
        print("Output:", output_file)
        print("Report:", REPORT_FILE)

    except HTTPError as error:
        print("HTTP error:", error.code)

    except (URLError, TimeoutError):
        print("Network connection failed.")

    except (
        ValueError,
        UnicodeDecodeError,
        csv.Error,
        zipfile.BadZipFile
    ) as error:

        print("Validation error:", error)


if __name__ == "__main__":
    main()