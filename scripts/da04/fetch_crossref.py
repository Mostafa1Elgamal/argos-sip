
import hashlib
import html
import json
import re
import time
import unicodedata
import urllib.parse
import urllib.request
import urllib.error
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path


API_URL = (
    "https://api.crossref.org/prefixes/10.21608/works"
)

DOI_PREFIX = "10.21608"

ROWS_PER_QUERY = 50

QUERIES = {
    "sharia": "الشريعة الإسلامية",
    "law": "القانون المصري",
}

BASE_DIR = (
    Path.home()
    / "Argos-SIP-Candidate_Data"
)

OUTPUT_DIR = BASE_DIR / "crossref"

OUTPUT_FILE = (
    OUTPUT_DIR / "crossref_ekb_candidates.jsonl"
)

REPORT_FILE = (
    OUTPUT_DIR / "crossref_validation_report.json"
)

OPENALEX_FILE = (
    BASE_DIR
    / "openalex"
    / "openalex_corpus_arabic_candidates.jsonl"
)


def normalize_doi(value):
    if not isinstance(value, str):
        return ""

    value = value.strip().lower()

    for prefix in [
        "https://doi.org/",
        "http://doi.org/",
        "https://dx.doi.org/",
        "http://dx.doi.org/",
        "doi:",
    ]:
        if value.startswith(prefix):
            value = value[len(prefix):]
            break

    return value.strip()


def clean_abstract(value):
    if not isinstance(value, str):
        return ""

    value = re.sub(r"<[^>]+>", " ", value)
    value = html.unescape(value)

    return " ".join(value.split())


def arabic_letter_ratio(text):
    letters = [
        character for character in text
        if character.isalpha()
    ]

    if not letters:
        return 0

    arabic_count = sum(
        "ARABIC" in unicodedata.name(character, "")
        for character in letters
    )

    return arabic_count / len(letters)


def first_value(values):
    if isinstance(values, list) and values:
        return values[0]
    return None


def publication_year(item):
    for field in [
        "published",
        "published-print",
        "published-online",
        "issued",
    ]:
        parts = item.get(field, {}).get("date-parts", [])

        if parts and parts[0]:
            return parts[0][0]

    return None


def fetch_records(query, abstract_only, email):
    filters = ["type:journal-article"]

    if abstract_only:
        filters.append("has-abstract:true")

    params = {
        "query.bibliographic": query,
        "filter": ",".join(filters),
        "rows": ROWS_PER_QUERY,
    }

    if email:
        params["mailto"] = email

    url = API_URL + "?" + urllib.parse.urlencode(params)

    user_agent = "Argos-SIP-DA04/1.0"

    if email:
        user_agent += f" (mailto:{email})"

    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": user_agent,
            "Accept": "application/json",
        },
    )

    for attempt in range(1, 4):
        try:
            with urllib.request.urlopen(
                request, timeout=60
            ) as response:
                data = json.load(response)

            return data["message"]

        except urllib.error.HTTPError as error:
            print(f"HTTP error: {error.code}")

            if error.code not in [
                429, 500, 502, 503, 504
            ]:
                raise

            retry_after = error.headers.get(
                "Retry-After", ""
            )

            delay = (
                int(retry_after)
                if retry_after.isdigit()
                else attempt * 10
            )

        except (urllib.error.URLError, TimeoutError):
            print("Network connection failed.")
            delay = attempt * 10

        if attempt < 3:
            print(f"Retrying in {delay} seconds...")
            time.sleep(delay)

    raise RuntimeError("Crossref request failed.")


def load_openalex_dois():
    if not OPENALEX_FILE.is_file():
        print("OpenAlex corpus not found.")
        return None

    dois = set()

    with OPENALEX_FILE.open(
        encoding="utf-8-sig"
    ) as file:
        for line in file:
            if not line.strip():
                continue

            record = json.loads(line)

            doi = normalize_doi(
                record.get("doi")
            )

            if doi:
                dois.add(doi)

    return dois


def prepare_record(item, category, abstract_only):
    doi = normalize_doi(item.get("DOI"))

    title = first_value(item.get("title", [])) or ""

    abstract = clean_abstract(
        item.get("abstract")
    )

    licenses = item.get("license") or []

    license_urls = sorted({
        entry.get("URL")
        for entry in licenses
        if entry.get("URL")
    })

    return {
        "record_id": f"crossref:{doi}",
        "doi": doi,
        "title": title,
        "authors": [
            {
                "given": author.get("given"),
                "family": author.get("family"),
                "orcid": author.get("ORCID"),
            }
            for author in item.get("author", [])
        ],
        "journal": first_value(
            item.get("container-title", [])
        ),
        "publisher": item.get("publisher"),
        "year": publication_year(item),
        "language": item.get("language"),
        "work_type": item.get("type"),
        "issn": item.get("ISSN", []),
        "category_candidates": [category],
        "query_modes": [
            "has_abstract"
            if abstract_only
            else "general"
        ],
        "abstract_available": bool(abstract),
        "abstract_arabic_ratio": round(
            arabic_letter_ratio(abstract), 4
        ),
        "title_arabic_ratio": round(
            arabic_letter_ratio(title), 4
        ),
        "abstract_looks_arabic": (
            len(abstract) > 0
            and arabic_letter_ratio(abstract) >= 0.60
        ),
        "title_looks_arabic": (
            arabic_letter_ratio(title) >= 0.60
        ),
        "reported_license_urls": license_urls,
        "reported_license_entries": licenses,
        "full_text_links_reported": bool(
            item.get("link")
        ),
        "source": "Crossref",
        "source_url": f"https://doi.org/{doi}",
        "doi_prefix": DOI_PREFIX,
        "abstract_license_status": "unverified",
        "rights_status": "pending",
        "topical_relevance": "pending_review",
        "retrieved_at": datetime.now(
            timezone.utc
        ).isoformat(),
    }


def main():
    OUTPUT_DIR.mkdir(
        parents=True, exist_ok=True
    )

    email = input(
        "Enter contact email (optional, Enter to skip): "
    ).strip()

    records = {}
    query_results = []

    total_retrieved = 0
    duplicate_hits = 0
    missing_dois = 0
    unexpected_prefixes = 0

    for category, query in QUERIES.items():
        for abstract_only in [False, True]:

            mode = (
                "has_abstract"
                if abstract_only
                else "general"
            )

            print(f"\nCollecting: {category} | {mode}")

            message = fetch_records(
                query, abstract_only, email
            )

            items = message.get("items", [])

            total_retrieved += len(items)

            query_results.append({
                "category": category,
                "query": query,
                "mode": mode,
                "matching_results": message.get(
                    "total-results"
                ),
                "retrieved": len(items),
            })

            print(
                "Matching works:",
                message.get("total-results")
            )

            print("Retrieved:", len(items))

            for item in items:
                doi = normalize_doi(
                    item.get("DOI")
                )

                if not doi:
                    missing_dois += 1
                    continue

                if not doi.startswith(
                    DOI_PREFIX + "/"
                ):
                    unexpected_prefixes += 1
                    continue

                if doi in records:
                    duplicate_hits += 1

                    existing = records[doi]

                    if category not in existing[
                        "category_candidates"
                    ]:
                        existing[
                            "category_candidates"
                        ].append(category)

                    if mode not in existing[
                        "query_modes"
                    ]:
                        existing[
                            "query_modes"
                        ].append(mode)

                    continue

                records[doi] = prepare_record(
                    item, category, abstract_only
                )

            time.sleep(1)

    openalex_dois = load_openalex_dois()

    record_list = list(records.values())

    overlap_count = None
    new_doi_count = None

    if openalex_dois is not None:
        overlap_count = sum(
            record["doi"] in openalex_dois
            for record in record_list
        )

        new_doi_count = (
            len(record_list) - overlap_count
        )

    for record in record_list:
        record["exists_in_openalex"] = (
            record["doi"] in openalex_dois
            if openalex_dois is not None
            else None
        )

    with OUTPUT_FILE.open(
        "w", encoding="utf-8"
    ) as file:
        for record in record_list:
            file.write(
                json.dumps(
                    record,
                    ensure_ascii=False
                ) + "\n"
            )

    with OUTPUT_FILE.open("rb") as file:
        sha256 = hashlib.file_digest(
            file, "sha256"
        ).hexdigest()

    license_counts = Counter(
        url
        for record in record_list
        for url in record["reported_license_urls"]
    )

    report = {
        "source": "Crossref",
        "api_url": API_URL,
        "doi_prefix": DOI_PREFIX,
        "experiment_type": "metadata_pilot",
        "reviewed_at": datetime.now(
            timezone.utc
        ).isoformat(),
        "query_results": query_results,
        "successful_queries": len(query_results),
        "total_retrieved": total_retrieved,
        "unique_records": len(record_list),
        "duplicate_hits_removed": duplicate_hits,
        "missing_doi_hits": missing_dois,
        "unexpected_prefix_hits": unexpected_prefixes,
        "duplicate_output_dois": (
            len(record_list)
            - len({
                r["doi"] for r in record_list
            })
        ),
        "empty_titles": sum(
            not r["title"].strip()
            for r in record_list
        ),
        "records_with_abstracts": sum(
            r["abstract_available"]
            for r in record_list
        ),
        "records_without_abstracts": sum(
            not r["abstract_available"]
            for r in record_list
        ),
        "arabic_looking_titles": sum(
            r["title_looks_arabic"]
            for r in record_list
        ),
        "arabic_looking_abstracts": sum(
            r["abstract_looks_arabic"]
            for r in record_list
        ),
        "language_distribution": dict(
            Counter(
                r["language"] or "not_reported"
                for r in record_list
            )
        ),
        "records_with_reported_license": sum(
            bool(r["reported_license_urls"])
            for r in record_list
        ),
        "records_without_reported_license": sum(
            not r["reported_license_urls"]
            for r in record_list
        ),
        "reported_license_url_counts": dict(
            license_counts
        ),
        "full_text_links_reported": sum(
            r["full_text_links_reported"]
            for r in record_list
        ),
        "openalex_comparison_performed": (
            openalex_dois is not None
        ),
        "openalex_overlap_records": overlap_count,
        "dois_not_found_in_openalex": new_doi_count,
        "output_file": OUTPUT_FILE.name,
        "file_size_bytes": OUTPUT_FILE.stat().st_size,
        "sha256": sha256,
        "abstract_text_saved": False,
        "full_text_downloaded": False,
        "abstract_rights_status": "pending",
        "topical_relevance_status": "pending",
        "production_ingestion": "not_approved",
    }

    with REPORT_FILE.open(
        "w", encoding="utf-8"
    ) as file:
        json.dump(
            report,
            file,
            ensure_ascii=False,
            indent=2,
        )

    print("\nCrossref validation summary")
    print("-" * 40)

    for field in [
        "total_retrieved",
        "unique_records",
        "duplicate_hits_removed",
        "duplicate_output_dois",
        "empty_titles",
        "records_with_abstracts",
        "records_without_abstracts",
        "arabic_looking_abstracts",
        "records_with_reported_license",
        "records_without_reported_license",
        "openalex_overlap_records",
        "dois_not_found_in_openalex",
    ]:
        print(f"{field}: {report[field]}")

    print("\nMetadata saved to:", OUTPUT_FILE)
    print("Report saved to:", REPORT_FILE)
    print("Abstract rights: pending verification.")


if __name__ == "__main__":
    main()


