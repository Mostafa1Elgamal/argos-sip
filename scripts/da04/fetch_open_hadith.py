import csv
import io
import sys
import json
import zipfile
import hashlib

from pathlib import Path, PurePosixPath
from collections import Counter
from datetime import datetime, timezone
from urllib.request import urlopen


SOURCE_URL = (
    "https://github.com/mhashim6/Open-Hadith-Data"
)

UPSTREAM_URL = (
    "https://github.com/ceefour/hadith-islamware"
)

REFERENCE_COMMIT = (
    "1515f6cba21efed20d8916bf55acef1dffa0d2d5"
)

DOWNLOAD_URL = (
    SOURCE_URL + "/archive/" + REFERENCE_COMMIT + ".zip"
)

REFERENCE_SHA256 = (
    "ef57c9ed193386bc338bfa66975adbe0ed"
    "ce557b5c1c3c766e997cac3ba28e35"
)

DATA_DIR = (
    Path.home()
    / "Argos-SIP-Candidate_Data"
    / "hadith"
    / "open_hadith"
)

REPORT_FILE = (
    DATA_DIR / "open_hadith_validation_report.json"
)

EXPECTED_COLLECTIONS = {
    "Sahih_Al-Bukhari": 7008,
    "Sahih_Muslim": 5362,
    "Sunan_Abu-Dawud": 4590,
    "Sunan_Al-Tirmidhi": 3891,
    "Sunan_Al-Nasai": 5662,
    "Sunan_Ibn-Maja": 4332,
    "Maliks_Muwataa": 1594,
    "Musnad_Ahmad_Ibn-Hanbal": 26363,
    "Sunan_Al-Darimi": 3367,
}

NO_ELABORATION = {
    "Musnad_Ahmad_Ibn-Hanbal",
    "Sunan_Al-Darimi",
}

csv.field_size_limit(10 * 1024 * 1024)


def load_archive():

    if "--download" in sys.argv:

        approval = input(
            "Has this download received project "
            "and applicable rights approval? (yes/no): "
        ).strip().lower()

        if approval != "yes":
            raise ValueError("Download not approved.")

        with urlopen(DOWNLOAD_URL, timeout=180) as response:
            data = response.read(80 * 1024 * 1024 + 1)

        if len(data) > 80 * 1024 * 1024:
            raise ValueError("Archive exceeds size limit.")

        return data, "automated_download"

    path = input(
        "Enter the path of Open-Hadith-Data-master.zip: "
    ).strip().strip('"')

    archive_path = Path(path).expanduser()

    if not archive_path.is_file():
        raise ValueError("ZIP archive not found.")

    return archive_path.read_bytes(), "existing_local_archive"


def validate_csv(archive, member, expected_columns):

    ids = []
    invalid_rows = 0
    empty_ids = 0
    empty_texts = 0
    total_rows = 0

    with archive.open(member) as raw_file:

        with io.TextIOWrapper(
            raw_file,
            encoding="utf-8-sig",
            newline=""
        ) as text_file:

            reader = csv.reader(text_file)

            for row in reader:

                if not row:
                    continue

                total_rows += 1

                if len(row) != expected_columns:
                    invalid_rows += 1
                    continue

                record_id = row[0].strip()

                if not record_id:
                    empty_ids += 1
                else:
                    ids.append(record_id)

                if not row[1].strip():
                    empty_texts += 1

    duplicate_ids = sum(
        count - 1
        for count in Counter(ids).values()
        if count > 1
    )

    return ids, {
        "file_name": PurePosixPath(member).name,
        "records": total_rows,
        "columns": expected_columns,
        "invalid_rows": invalid_rows,
        "empty_ids": empty_ids,
        "duplicate_ids": duplicate_ids,
        "empty_hadith_texts": empty_texts,
    }


def main():

    try:

        raw_data, acquisition_mode = load_archive()

        file_sha256 = hashlib.sha256(
            raw_data
        ).hexdigest()

        with zipfile.ZipFile(
            io.BytesIO(raw_data)
        ) as archive:

            names = archive.namelist()

            license_present = any(
                PurePosixPath(name).name == "LICENSE"
                for name in names
            )

            collections = {}

            total_records = 0
            total_csv_files = 0

            all_passed = license_present

            archive_commit = archive.comment.decode(
                "ascii", errors="replace"
            )

            for collection, expected_count in (
                EXPECTED_COLLECTIONS.items()
            ):

                print("Validating:", collection)

                files = [
                    name for name in names
                    if name.lower().endswith(".csv")
                    and PurePosixPath(name).parent.name
                    == collection
                ]

                if len(files) != 2:
                    raise ValueError(
                        f"Unexpected file count: {collection}"
                    )

                plain = [
                    name for name in files
                    if "mushakkala" not in name
                ]

                diacritized = [
                    name for name in files
                    if "mushakkala" in name
                ]

                if len(plain) != 1 or len(diacritized) != 1:
                    raise ValueError(
                        f"Unexpected text variants: {collection}"
                    )

                plain_ids, plain_report = validate_csv(
                    archive,
                    plain[0],
                    2
                )

                column_count = (
                    2 if collection in NO_ELABORATION else 3
                )

                marked_ids, marked_report = validate_csv(
                    archive,
                    diacritized[0],
                    column_count
                )

                ids_aligned = plain_ids == marked_ids

                passed = (
                    plain_report["records"] == expected_count
                    and marked_report["records"] == expected_count
                    and ids_aligned
                    and all(
                        report[field] == 0
                        for report in (
                            plain_report,
                            marked_report
                        )
                        for field in (
                            "invalid_rows",
                            "empty_ids",
                            "duplicate_ids",
                            "empty_hadith_texts",
                        )
                    )
                )

                collections[collection] = {
                    "expected_records": expected_count,
                    "non_diacritized": plain_report,
                    "diacritized": marked_report,
                    "id_alignment": ids_aligned,
                    "elaboration_available": (
                        collection not in NO_ELABORATION
                    ),
                    "validation": (
                        "passed" if passed else "failed"
                    ),
                }

                total_records += marked_report["records"]
                total_csv_files += len(files)

                all_passed = all_passed and passed

                print(
                    "Records:", marked_report["records"],
                    "| Validation:", passed
                )

            actual_csv_files = sum(
                name.lower().endswith(".csv")
                for name in names
            )

            all_passed = (
                all_passed
                and actual_csv_files == 18
                and total_records == 62169
            )

        report = {
            "source": "Open-Hadith-Data",
            "source_url": SOURCE_URL,
            "upstream_url": UPSTREAM_URL,
            "download_url": DOWNLOAD_URL,
            "acquisition_mode": acquisition_mode,
            "reference_commit": REFERENCE_COMMIT,
            "archive_commit_comment": archive_commit,
            "reviewed_at": datetime.now(
                timezone.utc
            ).isoformat(),
            "archive_size_bytes": len(raw_data),
            "sha256": file_sha256,
            "matches_existing_archive": (
                file_sha256 == REFERENCE_SHA256
            ),
            "collection_count": len(collections),
            "total_csv_files": total_csv_files,
            "records_per_text_variant": total_records,
            "license_file_present": license_present,
            "declared_database_license": "ODbL 1.0",
            "declared_content_license": "DbCL 1.0",
            "upstream_rights_status": "unresolved",
            "production_ingestion": "not_approved",
            "structural_validation": (
                "passed" if all_passed else "failed"
            ),
            "collections": collections,
        }

        DATA_DIR.mkdir(parents=True, exist_ok=True)

        if acquisition_mode == "automated_download" and all_passed:

            output_archive = (
                DATA_DIR
                / f"Open-Hadith-Data-{REFERENCE_COMMIT}.zip"
            )

            if not output_archive.exists():
                output_archive.write_bytes(raw_data)

        with REPORT_FILE.open(
            "w", encoding="utf-8"
        ) as file:

            json.dump(report, file, indent=2)

        print("\nValidation summary")
        print("Collections:", len(collections))
        print("CSV files:", total_csv_files)
        print("Records per variant:", total_records)
        print("Validation:", report["structural_validation"])
        print("Upstream rights: unresolved")
        print("Report:", REPORT_FILE)

    except (
        ValueError,
        OSError,
        zipfile.BadZipFile,
        UnicodeDecodeError,
        csv.Error
    ) as error:

        print("Error:", error)


if __name__ == "__main__":
    main()