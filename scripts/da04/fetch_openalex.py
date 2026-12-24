import json
import time

from collections import Counter
from datetime import datetime, timezone
from getpass import getpass
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen
from urllib.error import HTTPError, URLError


API_URL = "https://api.openalex.org/works"

TARGET_PER_GROUP = 5000
PER_PAGE = 100
MAX_REQUESTS_PER_GROUP = 150

TOPIC_GROUPS = {
    "sharia": [
        "T13646",
        "T13815",
        "T10794",
        "T11365",
    ],
    "law": [
        "T13096",
        "T14493",
        "T13376",
        "T13842",
        "T12767",
        "T12895",
        "T12339",
    ],
}

OUTPUT_DIR = (
    Path.home()
    / "Argos-SIP-Candidate_Data"
    / "openalex"
)

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "openalex_corpus_10000.jsonl"

seen_ids = set()
seen_dois = set()
counts = Counter()


def normalize_doi(doi):
    if not doi:
        return None

    doi = doi.strip().lower()

    for prefix in (
        "https://doi.org/",
        "http://doi.org/",
        "http://dx.doi.org/",
        "https://dx.doi.org/",
        "doi:",
    ):
        if doi.startswith(prefix):
            doi = doi[len(prefix):]
            break

    return doi.strip() or None


def reconstruct_abstract(inverted_index):
    if not inverted_index:
        return None

    positions = {}

    for word, indexes in inverted_index.items():
        for index in indexes:
            positions[index] = word

    return " ".join(
        positions[index]
        for index in sorted(positions)
    ).strip()


def load_existing_records():
    if not OUTPUT_FILE.exists():
        return

    with OUTPUT_FILE.open("r", encoding="utf-8") as file:
        for line in file:
            if not line.strip():
                continue

            record = json.loads(line)

            seen_ids.add(record["openalex_id"])

            doi = normalize_doi(record.get("doi"))

            if doi:
                seen_dois.add(doi)

            counts[record["category"]] += 1

    print("Existing records:", sum(counts.values()))


def fetch_page(api_key, topic_ids, cursor):
    params = {
        "api_key": api_key,
        "filter": (
            "language:ar,"
            "type:article,"
            "has_abstract:true,"
            "topics.id:" + "|".join(topic_ids)
        ),
        "per_page": PER_PAGE,
        "cursor": cursor,
    }

    url = API_URL + "?" + urlencode(params)

    with urlopen(url, timeout=60) as response:
        return json.load(response)


def build_record(work, category):
    openalex_id = work.get("id")
    doi = normalize_doi(work.get("doi"))

    title = (
        work.get("title")
        or work.get("display_name")
        or ""
    ).strip()

    abstract = reconstruct_abstract(
        work.get("abstract_inverted_index")
    )

    if not openalex_id or not title or not abstract:
        return None

    if work.get("language") != "ar":
        return None

    if work.get("is_retracted"):
        return None

    if openalex_id in seen_ids:
        return None

    if doi and doi in seen_dois:
        return None

    primary_location = (
        work.get("primary_location") or {}
    )

    best_oa_location = (
        work.get("best_oa_location") or {}
    )

    journal = primary_location.get("source") or {}
    open_access = work.get("open_access") or {}
    biblio = work.get("biblio") or {}

    authors = []

    for item in work.get("authorships", []):
        author = item.get("author") or {}

        authors.append({
            "name": author.get("display_name"),
            "openalex_author_id": author.get("id"),
            "orcid": author.get("orcid"),
        })

    retrieved_at = datetime.now(
        timezone.utc
    ).isoformat()

    full_text_url = best_oa_location.get("pdf_url")

    record_id = (
        f"doi:{doi}"
        if doi
        else f"openalex:{openalex_id.split('/')[-1]}"
    )

    return {
        "record_id": record_id,
        "openalex_id": openalex_id,
        "doi": doi,
        "title": title,
        "authors": authors,
        "journal": journal.get("display_name"),
        "issn": journal.get("issn"),
        "publisher": journal.get("host_organization_name"),
        "publication_year": work.get("publication_year"),
        "publication_date": work.get("publication_date"),
        "volume": biblio.get("volume"),
        "issue": biblio.get("issue"),
        "first_page": biblio.get("first_page"),
        "last_page": biblio.get("last_page"),
        "language": work.get("language"),
        "work_type": work.get("type"),
        "abstract": abstract,
        "abstract_source": "OpenAlex inverted index",
        "category": category,
        "topics": work.get("topics", []),
        "referenced_works": work.get("referenced_works", []),
        "cited_by_count": work.get("cited_by_count"),
        "is_retracted": work.get("is_retracted"),
        "is_open_access": open_access.get("is_oa"),
        "oa_status": open_access.get("oa_status"),
        "landing_page_url": primary_location.get(
            "landing_page_url"
        ),
        "full_text_url": full_text_url,
        "full_text_format": "PDF" if full_text_url else None,
        "full_text_status": (
            "link_available"
            if full_text_url
            else "not_checked"
        ),
        "source": "OpenAlex",
        "source_url": openalex_id,
        "crossref_url": (
            f"https://api.crossref.org/works/{doi}"
            if doi
            else None
        ),
        "metadata_license": "CC0",
        "metadata_license_url": (
            "https://creativecommons.org/publicdomain/zero/1.0/"
        ),
        "journal_license": None,
        "abstract_license": None,
        "content_license": best_oa_location.get("license"),
        "license_evidence_url": best_oa_location.get(
            "landing_page_url"
        ),
        "license_verification_status": "unverified",
        "rights_status": "pending",
        "validation_status": "needs_review",
        "retrieved_at": retrieved_at,
        "updated_at": work.get("updated_date"),
        "source_records": [
            {
                "provider": "OpenAlex",
                "source_id": openalex_id,
                "source_url": openalex_id,
                "retrieved_at": retrieved_at,
                "license": "CC0",
                "verified_fields": [],
            }
        ],
    }


def collect_group(api_key, category, topic_ids, file):
    cursor = "*"
    requests_count = 0

    print(f"\nCollecting: {category}")

    while (
        cursor
        and counts[category] < TARGET_PER_GROUP
        and requests_count < MAX_REQUESTS_PER_GROUP
    ):
        data = fetch_page(api_key, topic_ids, cursor)

        requests_count += 1

        if requests_count == 1:
            print(
                "Matching works:",
                data.get("meta", {}).get("count")
            )

        results = data.get("results", [])

        if not results:
            break

        for work in results:
            if counts[category] >= TARGET_PER_GROUP:
                break

            record = build_record(work, category)

            if record is None:
                continue

            file.write(
                json.dumps(record, ensure_ascii=False) + "\n"
            )

            file.flush()

            seen_ids.add(record["openalex_id"])

            if record["doi"]:
                seen_dois.add(record["doi"])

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

    print(f"Collected {category}: {counts[category]}")


def main():
    try:
        load_existing_records()
    except (ValueError, KeyError):
        print("Existing output needs validation before resuming.")
        return

    if all(
        counts[group] >= TARGET_PER_GROUP
        for group in TOPIC_GROUPS
    ):
        print("Target already reached.")
        return

    api_key = getpass("Enter your OpenAlex API key: ").strip()

    if not api_key:
        print("API key is required.")
        return

    try:
        with OUTPUT_FILE.open("a", encoding="utf-8") as file:
            for category, topic_ids in TOPIC_GROUPS.items():
                collect_group(
                    api_key,
                    category,
                    topic_ids,
                    file,
                )

    except HTTPError as error:
        print(f"\nHTTP error: {error.code}")

    except (URLError, TimeoutError):
        print("\nNetwork connection failed.")

    except KeyboardInterrupt:
        print("\nDownload stopped by user.")

    print("\nDownload summary")
    print("Sharia:", counts["sharia"])
    print("Law:", counts["law"])
    print("Total records:", sum(counts.values()))
    print("Output saved to:", OUTPUT_FILE)

    if all(
        counts[group] >= TARGET_PER_GROUP
        for group in TOPIC_GROUPS
    ):
        print("Target reached successfully.")
    else:
        print("Target not yet reached. Run again to continue.")

    print("Content rights: pending verification.")
    print("Topical relevance: pending validation.")


if __name__ == "__main__":
    main()