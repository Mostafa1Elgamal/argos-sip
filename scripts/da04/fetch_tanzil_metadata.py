import json
import re
import hashlib
import xml.etree.ElementTree as ET

from pathlib import Path
from collections import Counter
from datetime import datetime, timezone
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError


SOURCE_URL = (
    "https://tanzil.net/docs/Quran_Metadata"
)

DOWNLOAD_URL = (
    "https://tanzil.net/res/text/metadata/quran-data.xml"
)

DATA_DIR = (
    Path.home()
    / "Argos-SIP-Candidate_Data"
    / "tanzil"
)

QURAN_FILE = DATA_DIR / "quran-simple-v1.1-with-marks.txt"

OUTPUT_FILE = DATA_DIR / "quran-data.xml"

REPORT_FILE = (
    DATA_DIR / "tanzil_metadata_validation_report.json"
)


def load_quran_ids():

    verse_ids = set()

    with QURAN_FILE.open(
        "r", encoding="utf-8-sig"
    ) as file:

        for line in file:

            if not line.strip() or line.startswith("#"):
                continue

            surah_id, ayah_id, text = line.split("|", 2)

            verse_ids.add(
                (int(surah_id), int(ayah_id))
            )

    return verse_ids


def main():

    if not QURAN_FILE.exists():
        print("Quran text file not found.")
        return

    print("Downloading official Tanzil metadata...")

    try:

        request = Request(
            DOWNLOAD_URL,
            headers={
                "User-Agent": "Argos-SIP Research/1.0"
            },
        )

        with urlopen(request, timeout=60) as response:
            raw_data = response.read()

        root = ET.fromstring(raw_data)

        xml_text = raw_data.decode("utf-8-sig")

    except HTTPError as error:
        print("HTTP error:", error.code)
        return

    except (URLError, TimeoutError):
        print("Network connection failed.")
        return

    except (ET.ParseError, UnicodeDecodeError):
        print("Invalid XML response.")
        return

    surahs = list(root.iter("sura"))

    ids = []
    expected_verse_ids = set()

    empty_arabic_names = 0
    total_ayahs = 0

    try:

        for surah in surahs:

            surah_id = int(surah.attrib["index"])
            ayah_count = int(surah.attrib["ayas"])

            arabic_name = surah.get("name", "")

            ids.append(surah_id)
            total_ayahs += ayah_count

            if not arabic_name.strip():
                empty_arabic_names += 1

            for ayah_id in range(1, ayah_count + 1):

                expected_verse_ids.add(
                    (surah_id, ayah_id)
                )

    except (ValueError, KeyError):
        print("Unexpected metadata structure.")
        return

    duplicate_surah_ids = sum(
        count - 1
        for count in Counter(ids).values()
        if count > 1
    )

    actual_verse_ids = load_quran_ids()

    missing_verses = (
        expected_verse_ids - actual_verse_ids
    )

    unexpected_verses = (
        actual_verse_ids - expected_verse_ids
    )

    comments = re.findall(
        r"<!--(.*?)-->",
        xml_text,
        flags=re.DOTALL
    )

    rights_notices = [
        comment.strip()
        for comment in comments
        if re.search(
            r"copyright|license|licence|terms of use",
            comment,
            flags=re.IGNORECASE
        )
    ]

    passed = (
        len(surahs) == 114
        and total_ayahs == 6236
        and set(ids) == set(range(1, 115))
        and duplicate_surah_ids == 0
        and empty_arabic_names == 0
        and not missing_verses
        and not unexpected_verses
    )

    report = {
        "source": "Tanzil Project",
        "source_url": SOURCE_URL,
        "download_url": DOWNLOAD_URL,
        "retrieved_at": datetime.now(
            timezone.utc
        ).isoformat(),
        "file_name": OUTPUT_FILE.name,
        "format": "XML",
        "encoding": "UTF-8",
        "published_metadata_version": "1.0",
        "file_size_bytes": len(raw_data),
        "sha256": hashlib.sha256(
            raw_data
        ).hexdigest(),
        "total_surahs": len(surahs),
        "total_ayahs": total_ayahs,
        "duplicate_surah_ids": duplicate_surah_ids,
        "empty_arabic_names": empty_arabic_names,
        "missing_verse_ids": len(missing_verses),
        "unexpected_verse_ids": len(unexpected_verses),
        "matches_quran_verse_ids": (
            expected_verse_ids == actual_verse_ids
        ),
        "available_surah_fields": sorted(
            {
                field
                for surah in surahs
                for field in surah.attrib
            }
        ),
        "rights_notice_present": bool(rights_notices),
        "rights_notices": rights_notices,
        "metadata_license_status": "pending_review",
        "structural_validation": (
            "passed" if passed else "failed"
        ),
        "quran_text_file": QURAN_FILE.name,
"quran_text_sha256": hashlib.sha256(
    QURAN_FILE.read_bytes()
).hexdigest(),

    }

    print(json.dumps(report, indent=2))

    if not passed:
        print("Metadata validation failed.")
        return

    if OUTPUT_FILE.exists():

        if OUTPUT_FILE.read_bytes() != raw_data:
            print("Existing metadata differs. Not overwriting.")
            return

    else:
        OUTPUT_FILE.write_bytes(raw_data)

    with REPORT_FILE.open(
        "w", encoding="utf-8"
    ) as file:

        json.dump(
            report,
            file,
            ensure_ascii=False,
            indent=2
        )

    print("\nMetadata download completed.")
    print("Original XML preserved.")
    print("Report:", REPORT_FILE)


if __name__ == "__main__":
    main()