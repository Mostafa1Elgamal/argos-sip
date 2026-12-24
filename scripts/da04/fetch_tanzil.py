import json
import hashlib

from pathlib import Path
from datetime import datetime, timezone
from collections import Counter
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError


SOURCE_URL = "https://tanzil.net/download/"

DOWNLOAD_URL = (
    "https://tanzil.net/pub/download/index.php"
)

LICENSE_URL = (
    "https://tanzil.net/docs/Text_License"
)

OUTPUT_DIR = (
    Path.home()
    / "Argos-SIP-Candidate_Data"
    / "tanzil"
)

OUTPUT_FILE = OUTPUT_DIR / "quran-simple-v1.1-with-marks.txt"

REPORT_FILE = OUTPUT_DIR / "tanzil_with_marks_validation_report.json"
EXPECTED_SURAHS = 114
EXPECTED_AYAHS = 6236

REFERENCE_FILE_SHA256 = (
    "c8c2ea9e004cf3f4b7afc5ba00de859556"
    "f4ed09bd9cf5d1bc79e877406ef678"
)

REFERENCE_VERSES_SHA256 = (
    "d25401b9235ea0c77a2511b1edc5b5d28"
    "df1b3bcd0259d6657ec6e303dd8eee9"
)

PARAMETERS = {
    "quranType": "simple",
    "outType": "txt-2",
    "marks": "true",
    "sajdah": "true",
    "tatweel": "true",
    "agree": "true",
}


def download_text():

    url = DOWNLOAD_URL + "?" + urlencode(PARAMETERS)

    request = Request(
        url,
        headers={
            "User-Agent": "Argos-SIP Research/1.0"
        },
        method="GET",
    )

    with urlopen(request, timeout=60) as response:
        return response.read()
    
def validate_text(raw_data):

    content = raw_data.decode("utf-8-sig")

    verse_ids = set()
    surah_counts = Counter()
    verse_lines = []

    duplicate_ids = 0
    empty_verses = 0
    invalid_lines = 0

    for line in content.splitlines():

        if not line.strip() or line.startswith("#"):
            continue

        parts = line.split("|", 2)

        if len(parts) != 3:
            invalid_lines += 1
            continue

        try:
            surah_id = int(parts[0])
            ayah_id = int(parts[1])

        except ValueError:
            invalid_lines += 1
            continue

        verse_text = parts[2]

        if not verse_text.strip():
            empty_verses += 1

        verse_id = (surah_id, ayah_id)

        if verse_id in verse_ids:
            duplicate_ids += 1

        verse_ids.add(verse_id)
        surah_counts[surah_id] += 1
        verse_lines.append(line)

    copyright_present = (
        "Tanzil Project" in content
        and "Copyright (C)" in content
        and "Creative Commons Attribution 3.0" in content
    )

    version_verified = (
        "Simple, Version 1.1" in content
    )

    valid_surahs = (
        set(surah_counts) == set(range(1, 115))
    )

    contiguous_ayah_ids = all(
        (surah_id, ayah_id) in verse_ids
        for surah_id, count in surah_counts.items()
        for ayah_id in range(1, count + 1)
    )

    file_sha256 = hashlib.sha256(raw_data).hexdigest()

    verses_sha256 = hashlib.sha256(
        "\n".join(verse_lines).encode("utf-8")
    ).hexdigest()

    passed = (
        len(verse_lines) == EXPECTED_AYAHS
        and len(surah_counts) == EXPECTED_SURAHS
        and duplicate_ids == 0
        and empty_verses == 0
        and invalid_lines == 0
        and copyright_present
        and version_verified
        and valid_surahs
        and contiguous_ayah_ids
    )

    return {
        "source": "Tanzil Project",
        "source_url": SOURCE_URL,
        "download_url": DOWNLOAD_URL,
        "download_parameters": PARAMETERS,
        "license": "CC BY 3.0",
        "license_url": LICENSE_URL,
        "edition": "Simple",
        "version": "1.1" if version_verified else None,
        "retrieved_at": datetime.now(
            timezone.utc
        ).isoformat(),
        "file_name": OUTPUT_FILE.name,
        "encoding": "UTF-8",
        "format": "Pipe-delimited TXT",
        "file_size_bytes": len(raw_data),
        "total_surahs": len(surah_counts),
        "total_ayahs": len(verse_lines),
        "duplicate_verse_ids": duplicate_ids,
        "empty_verses": empty_verses,
        "invalid_lines": invalid_lines,
        "copyright_notice_present": copyright_present,
        "version_verified": version_verified,
        "valid_surah_ids": valid_surahs,
        "contiguous_ayah_ids": contiguous_ayah_ids,
        "sha256": file_sha256,
        "verses_sha256": verses_sha256,
        "matches_existing_file": (
            file_sha256 == REFERENCE_FILE_SHA256
        ),
        "matches_existing_verses": (
            verses_sha256 == REFERENCE_VERSES_SHA256
        ),
        "structural_validation": (
            "passed" if passed else "failed"
        ),
        "metadata_license_status": "pending",
    }


def main():

    print("Tanzil Quran Text Download")
    print("Terms:", LICENSE_URL)

    consent = input(
        "Have you read and accepted the terms? (yes/no): "
    ).strip().lower()

    if consent != "yes":
        print("Download cancelled.")
        return

    print("\nDownloading Tanzil Quran text...")

    try:
        raw_data = download_text()
        report = validate_text(raw_data)

    except HTTPError as error:
        print("HTTP error:", error.code)
        return

    except (URLError, TimeoutError):
        print("Network connection failed.")
        return

    except UnicodeDecodeError:
        print("Invalid UTF-8 response.")
        return

    print(json.dumps(report, indent=2))

    if report["structural_validation"] != "passed":
        print("Validation failed. File not saved.")
        return

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    if OUTPUT_FILE.exists():

        if OUTPUT_FILE.read_bytes() != raw_data:
            print("Existing file differs. Not overwriting.")
            return

    else:
        OUTPUT_FILE.write_bytes(raw_data)

    with REPORT_FILE.open("w", encoding="utf-8") as file:
        json.dump(report, file, indent=2)

    print("\nDownload completed successfully.")
    print("Original source text preserved.")
    print("Output:", OUTPUT_FILE)
    print("Report:", REPORT_FILE)

    if not report["matches_existing_verses"]:
        print("Verse comparison requires review.")


if __name__ == "__main__":
    main()