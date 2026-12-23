import json
import time
import unicodedata

from collections import Counter
from getpass import getpass
from urllib.error import HTTPError, URLError

import fetch_openalex as fetch


TARGET_PER_GROUP = 5000
MAX_REQUESTS_PER_GROUP = 250
MAX_RETRIES = 4

MIN_ARABIC_RATIO = 0.60
MIN_ARABIC_LETTERS = 40

ORIGINAL_FILE = (
    fetch.OUTPUT_DIR / "openalex_corpus_10000.jsonl"
)

OUTPUT_FILE = (
    fetch.OUTPUT_DIR
    / "openalex_corpus_arabic_candidates.jsonl"
)

counts = Counter()
seen_abstracts = set()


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


def load_original_ids():
    with ORIGINAL_FILE.open("r", encoding="utf-8") as file:

        for line in file:
            if not line.strip():
                continue

            record = json.loads(line)

            fetch.seen_ids.add(record["openalex_id"])

            if record.get("doi"):
                fetch.seen_dois.add(
                    fetch.normalize_doi(record["doi"])
                )


def load_existing_candidates():
    with OUTPUT_FILE.open("r", encoding="utf-8") as file:

        for line in file:
            if not line.strip():
                continue

            record = json.loads(line)

            counts[record["category"]] += 1

            fetch.seen_ids.add(record["openalex_id"])

            if record.get("doi"):
                fetch.seen_dois.add(
                    fetch.normalize_doi(record["doi"])
                )

            seen_abstracts.add(
                normalize_text(record["abstract"])
            )


def fetch_with_retry(api_key, topic_ids, cursor):

    for attempt in range(1, MAX_RETRIES + 1):

        try:
            return fetch.fetch_page(
                api_key,
                topic_ids,
                cursor
            )

        except HTTPError as error:

            if error.code not in (500, 502, 503, 504):
                raise

            if attempt == MAX_RETRIES:
                raise

        except (URLError, TimeoutError):

            if attempt == MAX_RETRIES:
                raise

        delay = 2 ** attempt

        print(
            f"Connection failed. "
            f"Retrying in {delay} seconds..."
        )

        time.sleep(delay)


def collect_group(api_key, category, topic_ids, file):

    cursor = "*"
    requests_count = 0

    print(f"\nCollecting additional {category} records")

    while (
        cursor
        and counts[category] < TARGET_PER_GROUP
        and requests_count < MAX_REQUESTS_PER_GROUP
    ):

        data = fetch_with_retry(
            api_key,
            topic_ids,
            cursor
        )

        requests_count += 1

        results = data.get("results", [])

        if not results:
            break

        for work in results:

            if counts[category] >= TARGET_PER_GROUP:
                break

            record = fetch.build_record(work, category)

            if record is None:
                continue

            abstract = record["abstract"]

            arabic_count, ratio = analyze_language(abstract)

            if arabic_count < MIN_ARABIC_LETTERS:
                continue

            if ratio < MIN_ARABIC_RATIO:
                continue

            normalized_abstract = normalize_text(abstract)

            if normalized_abstract in seen_abstracts:
                continue

            record["language_screening_status"] = "passed"

            record["arabic_letter_ratio"] = round(ratio, 4)

            file.write(
                json.dumps(
                    record,
                    ensure_ascii=False
                ) + "\n"
            )

            file.flush()

            fetch.seen_ids.add(record["openalex_id"])

            if record["doi"]:
                fetch.seen_dois.add(record["doi"])

            seen_abstracts.add(normalized_abstract)

            counts[category] += 1

        print(
            f"{category}: "
            f"{counts[category]}/{TARGET_PER_GROUP} "
            f"| Request: {requests_count}"
        )

        next_cursor = data.get("meta", {}).get("next_cursor")

        if next_cursor == cursor:
            break

        cursor = next_cursor

        time.sleep(1)


def main():

    if not ORIGINAL_FILE.exists():
        print("Original dataset not found.")
        return

    if not OUTPUT_FILE.exists():
        print("Filtered candidate dataset not found.")
        return

    try:
        load_original_ids()
        load_existing_candidates()

    except (ValueError, KeyError):
        print("Existing datasets need validation.")
        return

    print("Existing Sharia records:", counts["sharia"])
    print("Existing Law records:", counts["law"])
    print("Existing total:", sum(counts.values()))

    if all(
        counts[group] >= TARGET_PER_GROUP
        for group in fetch.TOPIC_GROUPS
    ):
        print("Target already reached.")
        return

    api_key = getpass(
        "Enter your OpenAlex API key: "
    ).strip()

    if not api_key:
        print("API key is required.")
        return

    try:

        with OUTPUT_FILE.open(
            "a", encoding="utf-8"
        ) as file:

            for category, topic_ids in (
                fetch.TOPIC_GROUPS.items()
            ):

                collect_group(
                    api_key,
                    category,
                    topic_ids,
                    file
                )

    except HTTPError as error:
        print(f"\nHTTP error: {error.code}")

    except (URLError, TimeoutError):
        print("\nNetwork connection failed after retries.")

    except KeyboardInterrupt:
        print("\nDownload stopped by user.")

    print("\nRefill summary")
    print("Sharia:", counts["sharia"])
    print("Law:", counts["law"])
    print("Total records:", sum(counts.values()))
    print("Output:", OUTPUT_FILE)

    if all(
        counts[group] >= TARGET_PER_GROUP
        for group in fetch.TOPIC_GROUPS
    ):
        print("Arabic candidate target reached successfully.")
    else:
        print("Target not yet reached.")

    print("Language screening: applied.")
    print("Rights verification: pending.")
    print("Topical relevance: pending review.")


if __name__ == "__main__":
    main()
    