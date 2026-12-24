# Arabic Data Sources and Licenses Study

## Task Information

- Project: Argos-SIP
- Task: DA-04
- Sprint: S0
- Prepared by: Jana Shahin (DA-2)
- Status: Initial Study Completed - Pending Review and Remaining Acquisition Tasks

## 1. Objective

This document evaluates Arabic data sources for the
Argos-SIP project, including their coverage, accessibility,
licensing conditions, and proposed data schemas.

## 2. Quran Data Source

### 2.1 Source Information

| Property | Details |
|---|---|
| Source | Tanzil Project |
| Language | Arabic |
| Content | Quran text |
| Coverage | 114 surahs, 6236 ayahs |
| Text Edition | Simple |
| Text Version | 1.1 (February 2021) |
| Selected Variant | With pause marks, sajdah signs, and tatweel |
| Access | Direct download |
| License | Creative Commons Attribution 3.0 |
| Source URL | https://tanzil.net/download/ |
| License URL | https://tanzil.net/docs/Text_License |
| Metadata URL | https://tanzil.net/docs/Quran_Metadata |
| Review Date | 2026-12-24 |

### 2.2 Usage Restrictions

- Preserve the original Quran text without modification.
- Clearly attribute the text to the Tanzil Project.
- Include a link to the official Tanzil website.
- Retain the original copyright notice.
- Preserve source edition and version information.
- Keep metadata licensing separate from Quran text licensing.
- Review the applicable conditions before integrating
  the dataset into the AI retrieval pipeline.

Verbatim copying and redistribution are permitted under
the published Tanzil text license and its stated conditions.

The original Quran text must not be modified.

### 2.3 Suitability for Argos-SIP

Tanzil is the preferred candidate reference source for
verifying Quranic quotations and verse references in
Arabic academic papers.

Potential applications include:

- Quranic quotation identification.
- Verse reference verification.
- Surah and ayah attribution.
- Citation matching.
- Quranic reference retrieval.

The original Quran text must be preserved throughout
storage, retrieval, display, and citation.

### 2.4 Existing Dataset Validation

| Property | Result |
|---|---|
| File Name | quran-simple.txt |
| Format | Pipe-delimited TXT |
| Encoding | UTF-8 |
| File Size | 1353105 bytes |
| Edition | Simple |
| Version | 1.1 |
| Total Surahs | 114 |
| Total Ayahs | 6236 |
| Duplicate Verse IDs | 0 |
| Empty Verse Texts | 0 |
| Copyright Notice | Present |
| Declared License | CC BY 3.0 |
| Structural Validation | Passed |

SHA-256:

`c8c2ea9e004cf3f4b7afc5ba00de859556f4ed09bd9cf5d1bc79e877406ef678`

The existing dataset contains surah identifiers,
ayah identifiers, and original Quran verse text.

Surah names are not included as separate fields
in the original text file.

### 2.5 Automated Acquisition

| Property | Details |
|---|---|
| Acquisition Script | scripts/da04/fetch_tanzil.py |
| Acquisition Method | HTTP GET |
| Download Endpoint | https://tanzil.net/pub/download/index.php |
| Download Date | 2026-12-24 |
| Quran Type | Simple |
| Output Type | txt-2 |
| Pause Marks | Enabled |
| Sajdah Signs | Enabled |
| Tatweel | Enabled |
| Terms Acceptance | Required at runtime |
| Output Format | Pipe-delimited TXT |
| Encoding | UTF-8 |

The acquisition script downloads the Quran text
directly from the official Tanzil source.

The downloaded file is preserved byte-for-byte,
including the original copyright notice.

The script performs structural validation and
calculates SHA-256 checksums.

All downloaded files are retained outside the
Git repository.

### 2.6 Initial Download Comparison

The first automated download used an HTTP POST request.

Although the downloaded file contained all 6236 verses,
it did not include the optional marks present in the
existing local dataset.

| Property | Existing File | Initial Download |
|---|---:|---:|
| File Size (bytes) | 1353105 | 1338090 |
| Surahs | 114 | 114 |
| Ayahs | 6236 | 6236 |
| Edition | Simple | Simple |
| Version | 1.1 | 1.1 |

#### Text Comparison Results

| Property | Result |
|---|---:|
| Exactly Matching Verses | 3228 |
| Verses with Formatting Differences | 3008 |
| Missing Verse IDs | 0 |
| Additional Verse IDs | 0 |
| Pause Marks Difference | 4364 |
| Sajdah Signs Difference | 15 |
| Tatweel Characters Difference | 939 |
| Additional Spaces | 4379 |
| Matching Verses After Comparison-Only Screening | 6236 |

All verse records matched after ignoring the identified
optional marks and whitespace differences for comparison
purposes only.

Neither original file was modified.

The acquisition configuration was subsequently updated
to use an HTTP GET request with the required marks enabled.

### 2.7 Final Selected Dataset Validation

| Property | Result |
|---|---|
| File Name | quran-simple-v1.1-with-marks.txt |
| Source | Official Tanzil Project |
| Acquisition Method | HTTP GET |
| Download Date | 2026-12-24 |
| Edition | Simple |
| Version | 1.1 |
| Format | Pipe-delimited TXT |
| Encoding | UTF-8 |
| File Size | 1353105 bytes |
| Total Surahs | 114 |
| Total Ayahs | 6236 |
| Duplicate Verse IDs | 0 |
| Empty Verse Texts | 0 |
| Invalid Lines | 0 |
| Copyright Notice | Present |
| Valid Surah IDs | Passed |
| Contiguous Ayah IDs | Passed |
| Version Verification | Passed |
| Structural Validation | Passed |
| Exact Match with Existing File | True |
| Exact Match with Existing Verses | True |

SHA-256:

`c8c2ea9e004cf3f4b7afc5ba00de859556f4ed09bd9cf5d1bc79e877406ef678`

Verse Records SHA-256:

`d25401b9235ea0c77a2511b1edc5b5d28df1b3bcd0259d6657ec6e303dd8eee9`

The final automated download is byte-for-byte identical
to the previously collected local Quran file.

The acquisition configuration discrepancy has been
resolved successfully.

No manual modifications were applied.

The existing local Quran dataset has therefore been
verified against the official Tanzil download.

### 2.8 Official Quran Metadata

| Property | Details |
|---|---|
| Source | Tanzil Project |
| Acquisition Script | scripts/da04/fetch_tanzil_metadata.py |
| File Name | quran-data.xml |
| Published Version | 1.0 |
| Format | XML |
| Encoding | UTF-8 |
| File Size | 77234 bytes |
| Download Date | 2026-12-24 |
| Source URL | https://tanzil.net/docs/Quran_Metadata |
| Download URL | https://tanzil.net/res/text/metadata/quran-data.xml |

Quran metadata provides structural and bibliographic
information required to enrich Quran verse records.

#### Available Surah Metadata Fields

| Field | Description |
|---|---|
| index | Surah identifier |
| name | Arabic surah name |
| tname | Transliterated surah name |
| ename | English surah name |
| ayas | Number of ayahs |
| start | Starting verse offset |
| order | Revelation order |
| rukus | Number of sections |
| type | Meccan or Medinan classification |

Additional metadata includes information about Quran
divisions, page references, and sajdah locations.

#### Metadata Validation

| Property | Result |
|---|---|
| Total Surahs | 114 |
| Total Ayahs | 6236 |
| Duplicate Surah IDs | 0 |
| Empty Arabic Surah Names | 0 |
| Missing Verse IDs | 0 |
| Unexpected Verse IDs | 0 |
| Quran Verse ID Alignment | Passed |
| Structural Validation | Passed |
| Explicit Rights Notice Detected | No |
| Metadata License | Pending verification |

SHA-256:

`8867c1d88191472adec9db694b3cd9f135b1a2ef580574d32cf888dcb22c5c7a`

The metadata identifiers were successfully matched
against the Quran text verse identifiers.

Both downloaded Quran text variants also contain
identical sets of verse identifiers.

#### Metadata License Assessment

The official metadata file is publicly downloadable.

However, no explicit rights notice was detected in
the XML file by the validation script.

The Quran text license must not automatically be
assigned to the metadata file.

Metadata-specific redistribution and production usage
permissions remain pending verification.

### 2.9 License and Usage Assessment

| Usage | Assessment |
|---|---|
| Quran Text License | CC BY 3.0 with published Tanzil conditions |
| Local Storage | Permitted under applicable terms |
| Verbatim Redistribution | Permitted subject to attribution and notice retention |
| Text Modification | Not allowed under Tanzil's stated terms |
| Commercial Application Use | Subject to compliance with applicable license terms |
| Metadata Redistribution | Pending separate verification |
| Search Indexing | Pending implementation compliance review |
| Embeddings | Pending compliance review |
| External LLM Processing | Pending compliance review |
| Production Adoption | Pending AI-2 approval |

Original source attribution and copyright notices
must be retained.

The original Quran text must remain unchanged.

### 2.10 Final Source Decision

| Property | Decision |
|---|---|
| Preferred Quran Source | Tanzil Project |
| Selected Edition | Simple 1.1 |
| Selected Variant | With marks |
| Existing Dataset | Retain |
| Reference File | quran-simple-v1.1-with-marks.txt |
| Metadata Source | Official Tanzil Quran Metadata |
| Metadata Format | XML |
| Proposed Structured Format | JSONL |
| Alternative Source | Official Tanzil text releases |
| Technical Validation | Passed |
| Automated Acquisition | Completed |
| Existing Dataset Integrity | Verified |
| Metadata License Clearance | Pending |
| AI-2 Approval | Pending |

The existing Quran dataset does not require replacement
because it is identical to the selected official
Tanzil download.

Tanzil Simple 1.1 is recommended as the primary candidate
for Quranic quotation and verse reference verification
in Argos-SIP.

### 2.11 Remaining Checks

- Confirm metadata-specific licensing conditions.
- Review search indexing and AI processing compliance.
- Confirm the proposed Quran Schema with AI-2.
- Obtain AI-2 approval before production adoption.

### 2.12 References

- https://tanzil.net/download/
- https://tanzil.net/docs/Text_License
- https://tanzil.net/docs/Quran_Metadata
- https://tanzil.net/docs/Quran_Text_Types
- https://creativecommons.org/licenses/by/3.0/

## 3. Hadith Data Sources

### 3.1 Source Information

| Property | Details |
|---|---|
| Source | HadeethEnc |
| Language | Arabic |
| Content | Selected Prophetic hadiths and explanations |
| Version | 1.8.0 |
| Last Update | 2026-10-14 |
| Access | Direct download and API |
| Available Formats | CSV, Excel, SQLite, PDF |
| License | Publisher-specific terms of use |
| Source URL | https://hadeethenc.com/ar/ |
| Terms URL | https://hadeethenc.com/en/ |
| API Documentation | https://hadeethenc.com/en/api-docs |

### 3.2 Usage Restrictions

- Preserve the original content and its meaning.
- Attribute the content to HadeethEnc.com.
- Retain the original version metadata.
- Follow the publisher's redistribution conditions.
- Verify permission for indexing, embeddings, and external
  LLM processing before production use.

### 3.3 Local Dataset Validation

| Property | Result |
|---|---|
| File Name | HadeethEnc.com_ar-v1.8.0.csv |
| Format | CSV |
| Encoding | UTF-8 |
| Total Records | 3582 |
| Total Columns | 9 |
| Duplicate IDs | 0 |
| Empty Hadith Texts | 0 |
| Source Metadata | Present |

Available fields:

- id
- title
- hadith_text
- explanation
- word_meanings
- benefits
- grade
- takhrij
- link

### 3.4 Suitability for Argos-SIP

HadeethEnc is a candidate supplementary reference
for verifying hadith quotations, attribution,
and authenticity grades in Arabic academic papers.

### 3.5 Coverage Limitations

- The dataset contains selected hadiths rather than
  complete hadith collections.
- Complete coverage of the nine required collections
  has not been established.
- Collection-specific hadith numbers are not provided
  as a dedicated field.
- An additional source is required for comprehensive
  hadith collection coverage.

### 3.6 Remaining Checks

- Evaluate alternative sources for the nine collections.
- Verify collection-specific numbering and editions.
- Confirm usage permissions for the RAG pipeline.
- Confirm the proposed schema with AI-2.

### 3.7 Alternative Source: Open-Hadith-Data

| Property | Details |
|---|---|
| Source | Open-Hadith-Data |
| Language | Arabic |
| Coverage | All nine required collections represented |
| Format | CSV |
| Encoding | UTF-8 |
| Source URL | https://github.com/mhashim6/Open-Hadith-Data |
| Original Source | https://github.com/ceefour/hadith-islamware |
| Database License | ODbL 1.0 |
| Content License | DbCL 1.0 |
| Database License URL | https://opendatacommons.org/licenses/odbl/1-0/ |
| Content License URL | https://opendatacommons.org/licenses/dbcl/1-0/ |
| Download Status | Downloaded |
| Evaluation Status | Locally validated; approval pending |
| Review Date | 2026-12-23 |

### 3.8 Collection Coverage

| Collection | Record Count |
|---|---:|
| Sahih al-Bukhari | 7008 |
| Sahih Muslim | 5362 |
| Sunan Abi Dawud | 4590 |
| Jami al-Tirmidhi | 3891 |
| Sunan al-Nasai | 5662 |
| Sunan Ibn Majah | 4332 |
| Muwatta Malik | 1594 |
| Musnad Ahmad | 26363 |
| Sunan al-Darimi | 3367 |
| Total | 62169 |

### 3.9 Local Dataset Validation

| Property | Result |
|---|---|
| Archive | Open-Hadith-Data-master.zip |
| Collections | 9 |
| CSV Files | 18 |
| Records per Text Variant | 62169 |
| Duplicate IDs within Collections | 0 |
| Empty Hadith Texts | 0 |
| ID Alignment between Variants | Passed |
| Encoding | UTF-8 |
| License File | Present |

Each collection provides two text variants:

- Arabic text without diacritics.
- Arabic text with diacritics.

Elaboration is available for seven collections.
Musnad Ahmad and Sunan al-Darimi do not include
elaboration.

The CSV files do not contain header rows.
Collection names are derived from directory names.

### 3.10 Proposed Source Strategy

- Use Open-Hadith-Data as the primary candidate
  for collection-level hadith retrieval.
- Retain HadeethEnc as a supplementary candidate
  for explanations and authenticity grades.
- Preserve the original diacritized text.
- Use the non-diacritized variant for search.
- Identify records using collection and source ID.
- Retain source attribution and license notices.
- Verify upstream data rights and license obligations.
- Verify completeness against authoritative editions.
- Confirm numbering systems and RAG usage permissions.
- Obtain AI-2 approval before production adoption.

### 3.11 License and Usage Assessment

| Usage | Assessment |
|---|---|
| Declared Database License | ODbL 1.0 |
| Declared Content License | DbCL 1.0 |
| Commercial Use | Not cleared; subject to verified upstream rights |
| Local Storage | Subject to applicable rights; candidate evaluation only |
| Modification | Subject to verified rights and applicable license conditions |
| Redistribution | Not approved until upstream rights are verified |
| Search Indexing | Pending compliance review |
| Embeddings | Pending compliance review |
| External LLM Processing | Pending compliance review |
| Upstream Content Rights | Unresolved |
| Production Approval | Pending |

Open-Hadith-Data explicitly declares ODbL 1.0 for
the database and DbCL 1.0 for its contents.

However, the authority to license the original
Islam Ware digital content has not been established.

Original source attribution and license notices
must be retained.

### 3.12 Upstream License and Provenance Verification

| Property | Details |
|---|---|
| Original Data Provider | Islam Ware |
| Original Website | https://www.islamware.com/app/downloads |
| Website Status | Inaccessible during review |
| Upstream Repository | https://github.com/ceefour/hadith-islamware |
| Archive Provider | Internet Archive - Wayback Machine |
| Archived Snapshot Date | 2013-12-29 |
| Archived Source | https://web.archive.org/web/20131229013503/http://www.islamware.com/app/downloads |
| Original Collection Count | 9 |
| Original Record Count | 62169 |
| Local Record Count | 62169 |
| Record Count Comparison | Matched across all nine collections |
| Original Copyright | Copyright 2006-2013 Islam Ware. All rights reserved. |
| Reported Upstream License | Unlicense (not independently verified) |
| Downstream Database License | ODbL 1.0 |
| Downstream Content License | DbCL 1.0 |
| Review Date | 2026-12-23 |
| Rights Clearance | Unresolved |

#### Archive Investigation

The archived Islam Ware download page confirms
the original availability of all nine hadith
collections, containing 62169 records.

The published record counts match the locally
validated Open-Hadith-Data files across all
nine collections.

This confirms record count consistency but does
not establish exact textual integrity or
completeness against authoritative editions.

#### Licensing Findings

- The original archived website contains an
  all-rights-reserved copyright notice.
- Free download availability does not establish
  redistribution or relicensing permissions.
- The hadith-islamware repository preserves the
  original copyright attribution.
- Open-Hadith-Data declares ODbL 1.0 and DbCL 1.0.
- Original provider permission has not been
  independently confirmed.
- Upstream rights remain unresolved.

#### Risk Assessment

- Risk ID: HAD-LIC-01
- Risk Type: Upstream licensing and provenance
- Severity: High (proposed)
- Technical Validation: Passed initial checks
- Licensing Validation: Unresolved
- Status: Open

#### Recommendation

Retain Open-Hadith-Data as a technically suitable
candidate source.

Production ingestion, redistribution, and external
LLM processing must remain pending until upstream
rights and applicable license obligations are confirmed.

#### References

- https://web.archive.org/web/20131229013503/http://www.islamware.com/app/downloads
- https://github.com/ceefour/hadith-islamware
- https://github.com/mhashim6/Open-Hadith-Data
- https://github.com/mhashim6/Open-Hadith-Data/blob/master/LICENSE
- https://opendatacommons.org/licenses/odbl/1-0/
- https://opendatacommons.org/licenses/dbcl/1-0/
- https://awesome.ecosyste.ms/projects/github.com%2Fceefour%2Fhadith-islamware

### 3.13 Automated HadeethEnc Acquisition and Validation

| Property | Result |
|---|---|
| Acquisition Script | scripts/da04/fetch_hadeethenc.py |
| Acquisition Method | HTTP GET |
| Download URL | https://hadeethenc.com/ar/browse/download/ar/csv |
| Download Date | 2026-12-24 |
| File Name | HadeethEnc.com_ar-v1.8.0.csv |
| Version | 1.8.0 |
| Source Last Update | 2026-10-14 |
| Format | CSV |
| Encoding | UTF-8 |
| File Size | 10451301 bytes |
| Total Records | 3582 |
| Total Columns | 9 |
| Invalid Rows | 0 |
| Empty IDs | 0 |
| Duplicate IDs | 0 |
| Empty Hadith Texts | 0 |
| Empty Word Meanings | 135 |
| Empty Benefits | 1 |
| Source Metadata | Present |
| Exact Match with Existing File | True |
| Structural Validation | Passed |
| Rights Status | Pending review |

SHA-256:

`81d58b15f67efe56a8e12dd274953019ad643e13b28500978c33bd6ecdcfed74`

The Arabic HadeethEnc dataset was downloaded directly
from the official publisher using an automated script.

The downloaded file is byte-for-byte identical
to the existing local dataset.

Original content and source metadata are preserved
without modification.

Missing optional word meanings and benefits do not
invalidate the corresponding hadith records.

HadeethEnc remains a supplementary candidate source
for hadith explanations, authenticity grades,
and attribution verification.

It does not establish complete coverage of the
nine required hadith collections.

Production ingestion and RAG usage remain pending
rights verification and AI-2 approval.

### 3.14 Open-Hadith-Data Reproducible Acquisition and Validation

| Property | Details |
|---|---|
| Script | scripts/da04/fetch_open_hadith.py |
| Source | Open-Hadith-Data |
| Acquisition Mode | Existing local archive |
| Archive | Open-Hadith-Data-master.zip |
| Reference Commit | 1515f6cba21efed20d8916bf55acef1dffa0d2d5 |
| Archive Size | 39846487 bytes |
| SHA-256 | ef57c9ed193386bc338bfa66975adbe0edce557b5c1c3c766e997cac3ba28e35 |
| Existing Archive Match | Passed |
| Collections | 9 |
| CSV Files | 18 |
| Records per Text Variant | 62169 |
| Encoding | UTF-8 |
| Invalid Rows | 0 |
| Empty IDs | 0 |
| Duplicate IDs within Collections and Variants | 0 |
| Empty Hadith Texts | 0 |
| ID Alignment between Variants | Passed |
| Collections with Elaboration | 7 |
| License File | Present |
| Declared Database License | ODbL 1.0 |
| Declared Content License | DbCL 1.0 |
| Upstream Rights | Unresolved |
| Structural Validation | Passed |
| Production Ingestion | Not approved |
| Review Date | 2026-12-24 |

#### Reproducible Download

The acquisition script supports an optional download
from a pinned repository commit.

Download URL:
https://github.com/mhashim6/Open-Hadith-Data/archive/1515f6cba21efed20d8916bf55acef1dffa0d2d5.zip

The archive commit identifier matches the reference commit.

Local archive validation was executed successfully.
The remote download mode has been implemented but
has not been executed or verified.

Remote acquisition remains subject to rights review
and project approval.

#### Validation Report

open_hadith_validation_report.json

The validation report includes collection-level
record counts, archive checksum, CSV structure,
identifier uniqueness, text availability,
and alignment between text variants.

#### Final Assessment

- All nine required collections are represented.
- Structural validation passed for all collections.
- The original archive remains unchanged.
- The dataset matches the previously evaluated archive.
- Collection completeness against authoritative editions
  remains unverified.
- Collection-specific numbering remains unverified.
- Upstream content rights remain unresolved.
- RAG ingestion, embeddings, and redistribution
  are not approved.
- AI-2 review and approval remain pending.
- Raw datasets are retained outside the Git repository.


## 4. Egyptian Legal Data Sources

### 4.1 Local Dataset Overview

| Property | Details |
|---|---|
| Country | Egypt |
| Language | Arabic |
| Content | Egyptian legislation |
| Total Files | 15 |
| TXT Files | 14 |
| PDF Files | 1 |
| TXT Encoding | UTF-8 |
| Source Verification | Partial |
| Version Verification | Pending |
| License Verification | Pending |
| Review Date | 2026-12-23 |

### 4.2 Local Dataset Inventory

| Law Name | Law Number | Year | Format |
|---|---|---|---|
| Civil Code | 131 | 1948 | PDF |
| Penal Code | 58 | 1937 | TXT |
| Criminal Procedure Law | 174 | 2025 | TXT |
| Labor Law | 14 | 2025 | TXT |
| Judicial Authority Law | 46 | 1972 | TXT |
| Prison Regulation Law | 396 | 1956 | TXT |
| Terrorist Entities Lists Law | 8 | 2015 | TXT |
| Counter-Terrorism Law | 94 | 2015 | TXT |
| Investment Law | 72 | 2017 | TXT |
| Education Law | 139 | 1981 | TXT |
| Supreme Constitutional Court Law | 48 | 1979 | TXT |
| Universal Health Insurance Law | 2 | 2018 | TXT |
| Emergency Law | 162 | 1958 | TXT |
| Civil Service Law | 81 | 2016 | TXT |
| Egyptian Constitution | N/A | 2019 amendments | TXT |

### 4.3 Initial Dataset Limitations

- The TXT files do not include direct source URLs.
- Official provenance must be verified for each law.
- Amendment dates must be checked against reliable
  legal sources.
- Publication dates and effective dates must be
  treated as separate fields.
- Historical, current, and future-effective versions
  must be clearly distinguished.
- The Civil Code PDF metadata identifies WIPO Lex
  as its source.
- Licensing and redistribution rights require
  further investigation.

### 4.4 Alternative Source: Egyptian Laws Dataset

| Property | Details |
|---|---|
| Dataset | Egyptian Laws and Legislations Dataset |
| Publisher | Sukuna404 |
| Platform | Hugging Face |
| Language | Arabic |
| Country | Egypt |
| Published Record Count | 479 |
| Data File Size | 8.02 MB |
| Format | Parquet |
| Split | Train |
| Access | Public |
| Declared License | MIT |
| Source URL | https://huggingface.co/datasets/Sukuna404/egyptian_laws_dataset |
| Dataset Card | https://huggingface.co/datasets/Sukuna404/egyptian_laws_dataset/blob/main/README.md |
| License Reference | https://opensource.org/license/mit |
| Download Status | Downloaded |
| Evaluation Status | Candidate source |
| Review Date | 2026-12-23 |

#### Available Fields

| Field | Data Type | Description |
|---|---|---|
| law_name | String | Law title and designation |
| text | String | Legal text |
| tokens | Integer | Token-related numeric value |
| __index_level_0__ | Integer | Dataset index |

The publisher reports that repealed legislation
has been filtered out.

However, the current legal status, completeness,
and authoritative versions of the records have
not been independently verified.

#### Suitability for Argos-SIP

The dataset is a candidate source for legal text
retrieval, citation verification, and semantic
search in Arabic academic research.

### 4.5 License and Usage Assessment

| Property | Assessment |
|---|---|
| Declared License | MIT |
| License Metadata | Present in README.md |
| Standalone License File | Not found |
| Original Data Sources | Not documented |
| Commercial Use | Not cleared; subject to the scope of MIT and verified upstream rights |
| Modification | Subject to verified rights and applicable license conditions |
| Redistribution | Not approved until original sources and applicable rights are verified |
| Local Storage | Subject to applicable rights; candidate evaluation only |
| Search Indexing | Pending compliance review |
| Embeddings | Pending compliance review |
| External LLM Processing | Pending compliance review |
| Production Approval | Pending |

Under the declared MIT license, applicable copyright
and permission notices must be retained.

The original sources and the authority to license
all dataset contents require further verification.

The declared MIT license does not independently
establish permission to reuse all upstream content.

Official legislative texts, database compilation,
editorial material, and third-party annotations
must be assessed separately.

### 4.6 Egyptian Legal Text Copyright Assessment

Egyptian Intellectual Property Law No. 82 of 2002,
Article 141, excludes official legal documents,
including laws and regulations, from copyright
protection.

However, creatively selected or arranged collections
may qualify for copyright protection.

Copyright protection may also apply to third-party
commentary, annotations, and other original material.

Therefore, official legislative texts must be
distinguished from third-party database content.

Legal Reference:
https://www.wipo.int/wipolex/en/legislation/details/22066

#### Remaining Checks

- Identify the original sources of the legal texts.
- Verify the scope of the declared MIT license.
- Validate all 479 records locally.
- Check for duplicate and incomplete records.
- Verify publication, amendment, and effective dates.
- Compare selected laws against authoritative sources.
- Confirm the proposed schema with AI-2.

### 4.7 Local Dataset Validation

| Property | Result |
|---|---|
| File Name | train-00000-of-00001.parquet |
| Format | Parquet |
| Total Records | 479 |
| Total Columns | 4 |
| Missing Values | 0 |
| Empty Law Names | 0 |
| Empty Legal Texts | 0 |
| Completely Duplicate Rows | 0 |
| Duplicate Law Names | 0 |
| Duplicate Text Groups | 5 |
| Records Affected by Text Duplication | 10 |
| Additional Duplicate Text Copies | 5 |
| Unique Legal Texts | 474 |

#### Data Types

| Column | Data Type | Missing Values |
|---|---|---:|
| law_name | String (Pandas object) | 0 |
| text | String (Pandas object) | 0 |
| tokens | Integer (int64) | 0 |
| __index_level_0__ | Integer (int64) | 0 |

#### Duplicate Text Findings

| Law Number | Year | Duplicate Records |
|---|---|---:|
| 177 | 2018 | 2 |
| 144 | 2017 | 2 |
| 11 | 2004 | 2 |
| 5 | 1991 | 2 |
| 94 | 1983 | 2 |

The dataset contains five groups of identical legal
texts associated with different law titles.

All original records are retained during source
evaluation. Duplicate resolution will be performed
during the data cleaning phase.

The published record count has been confirmed.
Legal accuracy, version validity, source provenance,
and completeness remain subject to verification.

### 4.8 Token Column Assessment

| Property | Result |
|---|---|
| Column | tokens |
| Data Type | int64 |
| Total Reported Tokens | 2424172 |
| Average per Record | 5060.90 |
| Median | 2024 |
| Minimum | 46 |
| Maximum | 65409 |
| Missing Values | 0 |
| Zero or Negative Values | 0 |
| Records Matching Whitespace Word Count | 449 |
| Records with Different Counts | 30 |
| Tokenizer Information | Not documented |

The reported token values match whitespace-based
word counts for 449 out of 479 records.

The remaining 30 records contain different counts.
The original tokenization method cannot be confirmed.

#### Recommendation

- Preserve the original tokens column.
- Do not rely on these values for model-specific chunking.
- Recalculate token counts using the selected model
  tokenizer during AI pipeline preparation.
- Confirm the tokenization strategy with AI-2.

### 4.9 Comparison with Existing Legal Dataset

| Property | Result |
|---|---|
| Existing Legal Files | 15 |
| New Dataset Records | 479 |
| Matched Existing Law Identities | 14 |
| Unmatched Existing Documents | 1 |
| Existing Inventory Coverage | 93.33% |
| Matching Method | Law number and year |
| Matched TXT File Pairs | 13 |
| Identical Text Pairs after Whitespace Normalization | 0 |

### 4.10 Reference Source: Manshurat Qanuniya

| Property | Details |
|---|---|
| Source | Manshurat Qanuniya |
| Provider | Law and Society Research Unit |
| Institution | American University in Cairo |
| Country | Egypt |
| Language | Arabic |
| Content | Legislation, regulations, judgments, and legal commentary |
| Access | Free public access |
| Format | HTML and downloadable documents |
| Source URL | https://manshurat.org/ |
| Copyright Policy | Author-specific rights |
| Policy URL | https://manshurat.org/node/21612 |
| Site-wide Open License | Not identified |
| Review Date | 2026-12-23 |
| Proposed Role | Legal reference and version verification |

#### Usage and Licensing Assessment

- The platform provides free access to legal materials.
- Authors retain rights over protected contributions
  unless otherwise specified.
- Permissions must be obtained where required.
- Official legislative texts must be distinguished
  from protected commentary and editorial material.
- Bulk extraction and RAG usage permissions
  require further verification.

#### Relevant Legal Documents

- Egyptian Constitution, amended in 2019:
  https://manshurat.org/node/14675

- Criminal Procedure Law No. 174 of 2025:
  https://manshurat.org/content/qnwn-ljrt-ljnyy-rqm-174-lsn-2025-0

- Labor Law No. 14 of 2025:
  https://manshurat.org/content/qnwn-lml-ljdyd-2025

#### Recommendation

Use Manshurat as a reference candidate for verifying
legal texts, amendment dates, and effective dates.

The platform lists laws corresponding to the
14 local TXT documents. However, exact file provenance
and textual integrity have not been established.

Retain original source links and verify the
applicable rights before bulk ingestion.

### 4.11 Reference Source: WIPO Lex

| Property | Details |
|---|---|
| Source | WIPO Lex |
| Provider | World Intellectual Property Organization |
| Coverage | Intellectual property and related legislation |
| Access | Free public access |
| Source URL | https://www.wipo.int/en/web/wipolex |
| Legal Terms | Service-specific Terms of Use |
| Terms URL | https://www.wipo.int/en/web/wipolex/terms-of-use |
| Review Date | 2026-12-23 |
| Proposed Role | Individual legal document verification |

#### Local Document Identification

| Property | Details |
|---|---|
| Local File | law-131-1948.pdf |
| Law | Egyptian Civil Code |
| Law Number | 131 |
| Year | 1948 |
| WIPO Lex Identifier | EG026 |
| Amendments Included | Up to Law No. 55 of 1970 |
| Source URL | https://www.wipo.int/wipolex/en/legislation/details/8362 |
| Version Currency | Requires verification |

The local PDF metadata identifies WIPO Lex as
its provider.

The corresponding WIPO Lex record incorporates
amendments up to August 1970. It must not be
assumed to represent the current consolidated law.

#### License and Usage Assessment

| Usage | Assessment |
|---|---|
| Academic and Non-commercial Research | Permitted subject to applicable conditions |
| Source Attribution | Required |
| Third-party Content Rights | Additional permissions may apply |
| Automated Queries | Prohibited |
| Web Scraping | Prohibited |
| Bulk Downloading | Prohibited |
| Bulk Storage | Prohibited |
| Bulk Redistribution | Prohibited |
| Commercial Use | Not cleared under the reviewed terms |
| External LLM Processing | Requires clarification |

Relevant terms: Sections 2.1.1, 2.2, and 2.3.

#### Recommendation

Use WIPO Lex for targeted legal reference
verification and permitted academic research.

Do not use it as an automated bulk collection
source under its current Terms of Use.

Verify document-level rights, legal currency,
and any additional permissions before adoption.

#### Coverage Findings

Fourteen of the fifteen existing legal documents
have corresponding law identities in the new dataset.

The Egyptian Constitution with its 2019 amendments
was not found as a standalone titled record.

Matching law identities does not establish identical
legal texts, authoritative editions, or current validity.

#### Version and Content Differences

Differences were identified between the original
TXT files and their corresponding new dataset records.

Examples include:

- Penal Code No. 58 of 1937.
- Prison Regulation Law No. 396 of 1956.
- Education Law No. 139 of 1981.
- Criminal Procedure Law No. 174 of 2025.

The existing Criminal Procedure Law file contains
an effective date referring to October 2027.
This date was not found in the corresponding
new dataset text.

#### Proposed Source Strategy

- Retain all original legal files.
- Evaluate the 479-record dataset as the primary
  candidate for broader legal retrieval coverage.
- Retain the Egyptian Constitution as a supplementary
  document, subject to source and rights verification.
- Verify legal versions against authoritative sources.
- Preserve effective dates and amendment information.
- Do not automatically replace existing files
  based on matching titles or law numbers.

### 4.12 Egyptian Laws Reproducible Acquisition and Validation

| Property | Details |
|---|---|
| Script | scripts/da04/fetch_egyptian_laws.py |
| Source | Sukuna404/egyptian_laws_dataset |
| Acquisition Mode | Existing local file |
| Reference Commit | 1c6b810d1cec03044c53634da63a51f0eb2fc7b3 |
| File Name | train-00000-of-00001.parquet |
| Format | Parquet |
| File Size | 8022984 bytes |
| SHA-256 | f515981169f1802f282a0e24000a937b6ebd35ff105f3555b4d693dc11c83bc1 |
| Reference File Match | Passed |
| Total Records | 479 |
| Total Columns | 4 |
| Empty Law Names | 0 |
| Empty Law Texts | 0 |
| Empty IDs | 0 |
| Duplicate IDs | 0 |
| Duplicate Law Names | 0 |
| Unique Texts | 474 |
| Duplicate Texts | 5 |
| Duplicate Text Groups | 5 |
| Token Count Matches | 449 |
| Token Count Mismatches | 30 |
| Invalid Token Values | 0 |
| Structural Validation | Passed |
| Declared Dataset License | MIT |
| Upstream Rights | Unresolved |
| Official Source Verification | Pending |
| Legal Currency Verification | Pending |
| Production Ingestion | Not approved |
| Review Date | 2026-12-24 |

#### Reproducible Download

Source URL:
https://huggingface.co/datasets/Sukuna404/egyptian_laws_dataset

Pinned Download URL:
https://huggingface.co/datasets/Sukuna404/egyptian_laws_dataset/resolve/1c6b810d1cec03044c53634da63a51f0eb2fc7b3/data/train-00000-of-00001.parquet

The acquisition script supports downloading the
dataset from a fixed repository commit.

The existing local file matches the SHA-256
checksum published by the source repository.

Local validation was executed successfully.
Remote download mode has been implemented but
has not been executed or verified.

Remote acquisition remains subject to rights
review and project approval.

#### Token Column Validation

The provided token counts were compared against
whitespace-based word counts.

- Matching records: 449 (93.74%).
- Mismatching records: 30 (6.26%).
- Invalid token values: 0.

The original tokenization method remains unverified.

The tokens column must not be treated as an
authoritative LLM token count.

#### Duplicate Text Assessment

The dataset contains 479 records and 474 unique
exact text values.

Five duplicate text groups were identified.

Duplicate texts must be reviewed against law names,
official references, and amendment histories before
deduplication.

No original records were removed or modified.

#### Validation Report

egyptian_laws_validation_report.json

#### Final Assessment

- Structural validation passed.
- Dataset identity and reference checksum verified.
- All required original fields are present.
- The original dataset remains unchanged.
- The declared MIT license is documented.
- Upstream content rights remain unresolved.
- Official legal references and amendments require
  further verification.
- Current legal validity has not been established.
- The 479 records must not be interpreted as 479
  distinct and currently effective laws.
- Deduplication requires further review.
- Production ingestion and redistribution remain
  pending approval.
- Raw datasets are retained outside the Git repository.
- AI-2 review and approval remain pending.

## 5. OpenITI Catalog

### 5.1 Source Information

| Property | Details |
|---|---|
| Source | OpenITI |
| Full Name | Open Islamicate Texts Initiative |
| Content | Classical Islamicate texts and bibliographic metadata |
| Languages | Arabic and Persian, among others |
| Access | Public |
| Primary Format | OpenITI mARkdown |
| Declared Corpus License | CC BY-NC-SA 4.0 |
| Source URL | https://openiti.org/ |
| Repository | https://github.com/OpenITI |
| Releases | https://github.com/OpenITI/RELEASE |
| License Documentation | https://github.com/OpenITI/documentation/blob/master/index.md |
| License URL | https://creativecommons.org/licenses/by-nc-sa/4.0/ |
| Review Date | 2026-12-23 |

### 5.2 Local Dataset Inventory

| Book URI | Title | School | Author Death (AH) | Upstream ID |
|---|---|---|---|---|
| 0179MalikIbnAnas.Muwatta | Al-Muwatta | Maliki | 179 | Shamela_0001699 |
| 0204Shafici.Umm | Al-Umm | Shafii | 204 | Unknown |
| 0264IbnYahyaMuzani.Mukhtasar | Mukhtasar al-Muzani | Shafii | 264 | Shamela_0001661 |
| 0311AbuBakrKhallal.WuqufWaTarajjul | Al-Wuquf wa al-Tarajjul | Hanbali | 311 | Shamela_0026883 |
| 0386IbnAbiZaydQayrawani.NawadirWaZiyadat | Al-Nawadir wa al-Ziyadat | Maliki | 386 | Shamela_0096257 |
| 0884IbnMuflih.MubdicFiSharhMuqnic | Al-Mubdi fi Sharh al-Muqni | Hanbali | 884 | JK_000787 |
| 1122MuhammadZarqani.SharhCalaMuwatta | Sharh al-Zarqani ala al-Muwatta | Maliki | 1122 | JK_000754 |

### 5.3 Initial Local Dataset Validation

| Property | Result |
|---|---|
| Total Local Books | 7 |
| Format | TXT |
| Encoding | UTF-8 |
| Identical Duplicate Files | 0 |
| Files with Metadata Headers | 6 |
| Files with Page Markers | 7 |
| Files with Section Markers | 7 |
| Metadata Missing | Al-Umm |
| Shamela Source Identifiers | 4 |
| JK Source Identifiers | 2 |
| Unverified Upstream Source | 1 |

#### School Coverage

- Maliki: 3 books.
- Shafii: 2 books.
- Hanbali: 2 books.
- Hanafi: 0 books.

#### Limitations

- The local collection does not cover all four
  major Sunni schools.
- The Al-Umm file lacks a complete metadata header.
- The exact OpenITI release and digital text versions
  have not been established.
- Page and section markers require validation
  against the corresponding editions.

### 5.4 Preliminary License Assessment

OpenITI declares the CC BY-NC-SA 4.0 license
for its corpus.

The license permits non-commercial use, adaptation,
and redistribution subject to attribution and
applicable share-alike requirements.

However, applying the declared corpus license
to individual local files requires verification
of their provenance and digital versions.

#### Remaining Checks

- Official OpenITI metadata catalog obtained and validated.
- Match all seven local books against catalog records.
- Identify the exact digital versions and editions.
- Verify upstream sources and licensing conditions.
- Review the permissions required for RAG usage.
- Confirm the proposed schema with AI-2.

### 5.5 Proposed Fiqh Corpus Expansion

The current local collection contains seven books
representing the Maliki, Shafii, and Hanbali schools.

The Hanafi school is not represented.

### 5.6 Additional Hanafi Source: Al-Mabsut

| Property | Details |
|---|---|
| Title | المبسوط |
| Author | Shams al-A'imma al-Sarakhsi |
| School | Hanafi |
| Author Death | 483 AH |
| Source | OpenITI |
| Original Digital Source | Al-Maktaba al-Shamela |
| Source ID | 5423 |
| Publisher | Dar al-Ma'rifa, Beirut |
| Publication Year | 1414 AH / 1993 AD |
| Corpus Release | 2025.1.9 |
| Version Status | Secondary |
| Format | OpenITI mARkdown |
| Encoding | UTF-8 |
| License | CC BY-NC-SA 4.0 |
| Original Source URL | https://old.shamela.ws/index.php/book/5423 |
| Corpus URL | https://zenodo.org/records/17767721 |
| License URL | https://creativecommons.org/licenses/by-nc-sa/4.0/ |
| Review Date | 2026-12-23 |

Version URI:

0483IbnAhmadSarakhsi.Mabsut.Shamela0005423-ara1

#### Local Dataset Validation

| Property | Result |
|---|---|
| File Size | 23,965,999 bytes |
| UTF-8 Validation | Passed |
| Metadata Header | Present |
| Original Source ID Match | Passed |
| Edition Metadata Match | Passed |
| Total Volumes | 30 |
| Total Page Markers | 6279 |
| Actual Volume Page Markers | 6278 |
| Initial Placeholder Page Marker | 1 |
| Duplicate Page Markers | 0 |
| Internal Page Sequence | Passed |
| Section Headings | 1030 |
| Catalog Token Count | 2484019 |
| Replacement Characters | 0 |
| Full Text Completeness | Pending edition comparison |

All volumes contain sequential page markers within
their recorded page ranges.

The catalog token count is reported using OpenITI's
metadata rather than an independently reproduced
tokenization procedure.

#### License and Usage Assessment

- The OpenITI corpus declares CC BY-NC-SA 4.0.
- Attribution and non-commercial restrictions apply.
- Share-alike obligations apply where required.
- The original Shamela edition metadata was verified.
- Shamela provides free access to its library.
- Explicit upstream redistribution permission for
  this digital edition has not been established.
- Editorial and publisher-added material requires
  additional review.
- RAG indexing, embeddings, and external LLM
  processing remain subject to compliance review.

References:

- https://openiti.org/documentation/
- https://creativecommons.org/licenses/by-nc-sa/4.0/
- https://old.shamela.ws/index.php/book/5423
- https://old.shamela.ws/index.php/page/official
- https://old.shamela.ws/index.php/page/about-shamela

#### Evaluation Status

Al-Mabsut is a candidate primary reference for
Hanafi jurisprudence in Argos-SIP.

Structural validation has passed.

Textual completeness, upstream redistribution
rights, RAG compliance, and AI-2 approval
remain pending.


### 5.7 Additional Hanafi Source: Bada'i al-Sana'i

| Property | Details |
|---|---|
| Title | بدائع الصنائع في ترتيب الشرائع |
| Author | Ala al-Din al-Kasani |
| School | Hanafi |
| Author Death | 587 AH |
| Source | OpenITI |
| Original Digital Source | Al-Maktaba al-Shamela |
| Source ID | 8183 |
| Publisher | Dar al-Kutub al-Ilmiyya |
| Edition | Second Edition |
| Publication Year | 1406 AH / 1986 AD |
| Corpus Release | 2025.1.9 |
| Version Status | Secondary |
| Format | OpenITI mARkdown |
| Encoding | UTF-8 |
| License | CC BY-NC-SA 4.0 |
| Original Source URL | https://old.shamela.ws/index.php/book/8183 |
| Corpus URL | https://zenodo.org/records/17767721 |
| License URL | https://creativecommons.org/licenses/by-nc-sa/4.0/ |
| Review Date | 2026-12-23 |

Version URI:

0587IbnMascudCalaDinKasani.BadaicSanaic.Shamela0008183-ara1

#### Local Dataset Validation

| Property | Result |
|---|---|
| File Size | 14,184,644 bytes |
| UTF-8 Validation | Passed |
| Metadata Header | Present |
| Original Source ID Match | Passed |
| Edition Metadata Match | Passed |
| Total Volumes | 7 |
| Total Page Markers | 2128 |
| Actual Volume Page Markers | 2127 |
| Initial Placeholder Page Marker | 1 |
| Duplicate Page Markers | 0 |
| Internal Page Sequence | Passed |
| Section Headings | 954 |
| Catalog Token Count | 1459607 |
| Replacement Characters | 0 |
| Full Text Completeness | Pending edition comparison |

All seven volumes contain sequential page markers
within their recorded page ranges.

The local metadata matches the historical Shamela
source record for the second edition published
in 1986.

The catalog token count is reported from OpenITI
metadata and has not been independently reproduced
using the official tokenization procedure.

No explicit editorial or footnote markers were
detected. This does not establish the absence
of copyrighted editorial material.

#### License and Usage Assessment

- The OpenITI corpus declares CC BY-NC-SA 4.0.
- Attribution and non-commercial restrictions apply.
- Share-alike obligations apply where required.
- The original Shamela source and edition metadata
  have been verified.
- Explicit upstream redistribution rights for the
  digital edition remain unverified.
- Editorial content requires additional review.
- RAG indexing, embeddings, and external LLM
  processing remain subject to compliance review.

References:

- https://openiti.org/documentation/
- https://creativecommons.org/licenses/by-nc-sa/4.0/
- https://old.shamela.ws/index.php/book/8183
- https://old.shamela.ws/index.php/page/official
- https://old.shamela.ws/index.php/page/about-shamela

#### Evaluation Status

Bada'i al-Sana'i is a candidate primary reference
for Hanafi jurisprudence in Argos-SIP.

The dataset has passed structural validation.

Full textual completeness, upstream redistribution
rights, RAG compliance, and AI-2 approval
remain pending.

### 5.8 Additional Hanafi Source: Al-Hidaya

| Property | Details |
|---|---|
| Title | الهداية في شرح بداية المبتدي |
| Author | Burhan al-Din al-Marghinani |
| Author Death | 593 AH |
| School | Hanafi |
| Source | OpenITI |
| Original Digital Source | Al-Maktaba al-Shamela |
| Source ID | 11820 |
| Editor | Talal Yusuf |
| Publisher | Dar Ihya al-Turath al-Arabi, Beirut |
| Publication Year | Not specified |
| Corpus Release | 2025.1.9 |
| Version Status | Secondary |
| License | CC BY-NC-SA 4.0 |
| Original Source URL | https://old.shamela.ws/index.php/book/11820 |
| Review Date | 2026-12-23 |

Version URI:

0593BurhanDinFarghaniMarghinani.HidayaFiSharhBidaya.Shamela0011820-ara1

#### Local Dataset Validation

| Property | Result |
|---|---|
| File Size | 3377489 bytes |
| Encoding | UTF-8 |
| Metadata Header | Present |
| Source ID Match | Passed |
| Available Edition Metadata Match | Passed |
| Total Volumes | 4 |
| Total Page Markers | 1238 |
| Actual Volume Page Markers | 1237 |
| Unique Actual Page Labels | 953 |
| Duplicate Page Marker Occurrences | 284 |
| Section Headings | 522 |
| Catalog Token Count | 344571 |
| Replacement Characters | 0 |
| Internal Page Sequence | Requires review |

Repeated page markers and a non-monotonic page
sequence were detected in the first volume.

Repeated page labels do not necessarily indicate
duplicated text.

Page numbers must not be used as unique record
identifiers.

The editor's contributions and upstream
redistribution permissions require further review.

Evaluation Status:
Candidate source; pagination review, licensing
clearance, and AI-2 approval pending.


### 5.9 Additional Shafi'i Source: Al-Majmu

| Property | Details |
|---|---|
| Title | المجموع شرح المهذب |
| Main Author | Al-Nawawi |
| Author Death | 676 AH |
| Additional Authors | Al-Subki and Al-Muti'i |
| School | Shafi'i |
| Source | OpenITI |
| Original Digital Source | Al-Maktaba al-Shamela |
| Source ID | 2186 |
| Publisher | Dar al-Fikr |
| Publication Year | Not specified |
| Corpus Release | 2025.1.9 |
| Version Status | Secondary |
| License | CC BY-NC-SA 4.0 (declared by OpenITI) |
| Original Source URL | https://old.shamela.ws/index.php/book/2186 |
| Review Date | 2026-12-23 |

Version URI:

0676Nawawi.Majmuc.Shamela0002186-ara1

#### Local Dataset Validation

| Property | Result |
|---|---|
| File Size | 27020543 bytes |
| Encoding | UTF-8 |
| Metadata Header | Present |
| Source ID Match | Passed |
| Observed Volumes | 20 |
| Total Page Markers | 9793 |
| Actual Volume Page Markers | 9791 |
| Duplicate Placeholder Markers | 1 |
| Missing Internal Page Labels | 8 |
| Section Headings | 410 |
| Catalog Token Count | 2790765 |
| Replacement Characters | 0 |
| Complete Authorship Mapping | Pending |

The file contains Al-Nawawi's original commentary
and continuations by Al-Subki and Al-Muti'i.

Page label 2 is absent from volumes 13 through 20.

The second continuation is explicitly identified
in the later volumes, and Al-Muti'i is identified
by name within volume 13.

Missing page labels do not establish that text
is missing.

#### Copyright and Attribution Risk

The entire text must not be attributed exclusively
to Al-Nawawi.

Al-Muti'i's modern continuation requires a separate
copyright and redistribution assessment.

A digitized printed edition of the continuation
contains a notice reserving printing rights to
the author and his heirs.

Reference:

https://maktabati.org/Fiqh_Usul/magm22_text.pdf

The exact authorship boundaries must be verified
before extracting individual passages.

The modern continuation must be excluded from
RAG ingestion until appropriate rights are verified.

Evaluation Status:
Candidate source; authorship segmentation and
rights clearance required before adoption.


### 5.10 Additional Hanbali Source: Al-Mughni

| Property | Details |
|---|---|
| Title | المغني |
| Author | Ibn Qudama al-Maqdisi |
| Author Death | 620 AH |
| School | Hanbali |
| Source | OpenITI |
| Original Digital Source | Al-Maktaba al-Shamela |
| Source ID | 8463 |
| Publisher | Maktabat al-Qahira |
| Publication Year | 1388 AH / 1968 AD |
| Corpus Release | 2025.1.9 |
| Version Status | Secondary |
| License | CC BY-NC-SA 4.0 |
| Original Source URL | https://old.shamela.ws/index.php/book/8463 |
| Review Date | 2026-12-23 |

Version URI:

0620IbnQudamaMaqdisi.Mughni.Shamela0008463-ara1

#### Local Dataset Validation

| Property | Result |
|---|---|
| File Size | 17874522 bytes |
| Encoding | UTF-8 |
| Metadata Header | Present |
| Source ID Match | Passed |
| Edition Metadata Match | Passed |
| Total Volumes | 10 |
| Total Page Markers | 5010 |
| Actual Volume Page Markers | 5009 |
| Duplicate Page Markers | 0 |
| Missing Internal Page Labels | 10 |
| Section Headings | 7667 |
| Catalog Token Count | 1813304 |
| Replacement Characters | 0 |
| Full Text Completeness | Pending verification |

The page sequence in volume 10 jumps from
page 117 to page 128.

Page labels 118 through 127 are absent.

Comparison against the printed edition is
required to determine whether this represents
missing text, omitted pages, or a markup issue.

Evaluation Status:
Candidate source; page verification, licensing
clearance, and AI-2 approval pending.


### 5.11 Proposed Fiqh Corpus Coverage

The proposed corpus combines seven existing
fiqh works and five additional candidate works.

| School | Existing Books | Additional Books | Proposed Total |
|---|---:|---:|---:|
| Hanafi | 0 | 3 | 3 |
| Maliki | 3 | 0 | 3 |
| Shafi'i | 2 | 1 | 3 |
| Hanbali | 2 | 1 | 3 |
| Total | 7 | 5 | 12 |

#### Proposed Book Inventory

| Book | Author | School |
|---|---|---|
| Al-Mabsut | Al-Sarakhsi | Hanafi |
| Bada'i al-Sana'i | Al-Kasani | Hanafi |
| Al-Hidaya | Al-Marghinani | Hanafi |
| Al-Muwatta | Malik ibn Anas | Maliki |
| Al-Nawadir wa al-Ziyadat | Ibn Abi Zayd al-Qayrawani | Maliki |
| Sharh al-Zurqani ala al-Muwatta | Al-Zurqani | Maliki |
| Al-Umm | Al-Shafi'i | Shafi'i |
| Mukhtasar al-Muzani | Al-Muzani | Shafi'i |
| Al-Majmu | Al-Nawawi and continuators | Shafi'i |
| Al-Wuquf wa al-Tarajjul | Abu Bakr al-Khallal | Hanbali |
| Al-Mubdi fi Sharh al-Muqni | Ibn Muflih | Hanbali |
| Al-Mughni | Ibn Qudama | Hanbali |

#### Additional Corpus Size

| Book | OpenITI Catalog Tokens |
|---|---:|
| Al-Mabsut | 2484019 |
| Bada'i al-Sana'i | 1459607 |
| Al-Hidaya | 344571 |
| Al-Majmu | 2790765 |
| Al-Mughni | 1813304 |
| Total | 8892266 |

Token counts are taken from the official
OpenITI catalog.

They represent the downloaded candidate texts,
not the final rights-cleared RAG corpus.

The proposed corpus provides balanced
book-level representation of the four
Sunni schools of jurisprudence.

However, equal book counts do not establish
equal topical coverage, equal corpus size,
or comprehensive jurisprudential coverage.

Additional sources may be considered based
on citation frequency and coverage gaps
identified in the academic evaluation dataset.

These may include:

- Islamic legal theory (Usul al-Fiqh).
- Islamic legal maxims (Qawa'id Fiqhiyyah).
- Comparative jurisprudence.
- Quranic exegesis.
- Contemporary jurisprudential references.

The corpus remains subject to data validation,
licensing review, and AI-2 approval.

#### Selection Criteria

- Relevance to Arabic academic research.
- Representation of different jurisprudential schools.
- Coverage of worship, transactions, and family law.
- Availability of reliable bibliographic metadata.
- Availability of page and chapter references.
- Verifiable digital text provenance and licensing.
- Compatibility with the proposed AI retrieval pipeline.

The proposed expansion is intended to improve
initial reference coverage.

It does not establish exhaustive coverage of
Islamic jurisprudence.

All additional books require edition verification
and license review before production adoption.

Future expansion should be guided by references
observed in the project's academic paper samples.



### 5.12 License and Usage Assessment

| Usage | Assessment |
|---|---|
| Declared Corpus License | CC BY-NC-SA 4.0 |
| Non-commercial Research | Permitted within applicable rights |
| Commercial Use | Not granted by the declared license |
| Local Storage | Subject to applicable rights and license terms |
| Modification | Subject to license conditions |
| Redistribution | Subject to attribution and share-alike requirements |
| Search Indexing | Pending compliance review |
| Embeddings | Pending compliance review |
| External LLM Processing | Pending compliance review |
| Original Digital Source Rights | Pending verification |
| Modern Editorial Content | Requires separate assessment |
| Modern Author Contributions | Requires separate assessment |

OpenITI publishes its corpus under the
CC BY-NC-SA 4.0 license.

The following requirements must be respected:

- Preserve source attribution.
- Retain the original version URI.
- Provide the applicable license URL.
- Identify modifications.
- Respect non-commercial restrictions.
- Apply share-alike requirements where applicable.
- Preserve original source files and page markers.
- Verify third-party intellectual property rights.

The OpenITI license does not independently establish
that every underlying edition, editorial contribution,
or modern continuation is cleared for redistribution.

Free access through Shamela does not automatically
establish unrestricted reuse or redistribution rights.

The modern continuation of Al-Majmu must remain
excluded from the ingestion pipeline until the
relevant permissions are established.

Public dataset redistribution and production RAG
adoption must remain pending until the licensing
and data quality issues are resolved.

#### Official References

- https://zenodo.org/records/17767721
- https://github.com/OpenITI/RELEASE
- https://openiti.org/documentation/
- https://creativecommons.org/licenses/by-nc-sa/4.0/
- https://old.shamela.ws/index.php/page/about-shamela
- https://old.shamela.ws/index.php/page/official

#### Review Status

- Official catalog review: Completed.
- Five additional candidate books: Downloaded.
- Basic structural validation: Completed.
- Pagination anomalies: Identified.
- Edition completeness checks: Pending.
- Upstream licensing clearance: Pending.
- RAG usage compliance: Pending.
- AI-2 approval: Pending.

### 5.13 OpenITI Catalog Reproducible Acquisition and Validation

| Property | Details |
|---|---|
| Script | scripts/da04/fetch_openiti_catalog.py |
| Source | OpenITI |
| Release Version | 2025.1.9 |
| Release DOI | 10.5281/zenodo.17767721 |
| Acquisition Mode | Official remote download |
| File Name | OpenITI_metadata_2025-1-9.tsv |
| Format | TSV |
| Encoding | UTF-8 |
| File Size | 12092756 bytes |
| MD5 | cb2226f64264efa964df9ef659d40199 |
| SHA-256 | 10a025fcfc1bf96d218096f0dfe1d9416f9ff277f092c42622cb012cc4da2a61 |
| Official MD5 Match | Passed |
| Existing Reference File Match | Passed |
| Total Records | 14107 |
| Total Columns | 27 |
| Unique Version URIs | 14107 |
| Duplicate Version URIs | 0 |
| Missing Version URIs | 0 |
| Unique Non-empty Book URIs | 9108 |
| Arabic-only Records | 13368 |
| Arabic Unique Non-empty Book URIs | 8756 |
| Primary Versions | 9539 |
| Secondary Versions | 4568 |
| Invalid Rows | 0 |
| Invalid Date Formats | 0 |
| Invalid Length Values | 0 |
| Structural Validation | Passed |
| Declared Corpus License | CC BY-NC-SA 4.0 |
| Metadata-specific Rights | Pending verification |
| Upstream Text Rights | Item-level review required |
| Production Ingestion | Not approved |
| Review Date | 2026-12-24 |

#### Reproducible Download

Official Release URL:
https://zenodo.org/records/17767721

Release DOI URL:
https://doi.org/10.5281/zenodo.17767721

Direct Download URL:
https://zenodo.org/records/17767721/files/OpenITI_metadata_2025-1-9.tsv?download=1

The official metadata catalog was successfully
downloaded using the acquisition script.

Both the published MD5 checksum and the previously
evaluated SHA-256 checksum were matched successfully.

The acquisition process is reproducible using the
specified OpenITI release.

Only the metadata catalog was downloaded.
The complete OpenITI text corpus was not downloaded.

#### Language Distribution

| Language Category | Records |
|---|---:|
| Arabic only | 13368 |
| Persian only | 679 |
| Other and multilingual records | 60 |
| Total | 14107 |

Arabic-only records represent approximately 94.76%
of the complete catalog.

Multilingual records containing Arabic are not
included in the Arabic-only subset count.

#### Metadata Completeness

| Field | Missing in Full Catalog | Missing in Arabic-only Subset |
|---|---:|---:|
| author_ar | 724 | 235 |
| title_ar | 1038 | 536 |
| date | 433 | 48 |
| book | 428 | 45 |

Missing metadata values must not be inferred
without independent supporting evidence.

The original date field must be preserved.

Its interpretation as an exact author death year
requires additional bibliographic verification.

#### Identifier Strategy

- Use version_uri as the unique digital version identifier.
- Use book to group different versions of the same work.
- Preserve the original language and status fields.
- Distinguish primary and secondary versions.
- Preserve missing metadata as null in derived records.
- Do not treat every version as a separate book.
- Do not merge different versions automatically.

#### Validation Report

openiti_catalog_validation_report.json

#### Final Assessment

- Official scripted acquisition completed successfully.
- Release identity and file integrity verified.
- Structural validation passed.
- The catalog contains bibliographic metadata for
  multiple languages and digital text versions.
- Arabic-only records have been counted separately.
- Missing bibliographic fields are documented.
- The original metadata file remains unchanged.
- The catalog is a candidate bibliographic reference
  source for Argos-SIP.
- Metadata-specific reuse rights remain pending.
- Individual text versions require separate
  provenance and licensing review.
- Production ingestion and RAG usage remain
  subject to rights review and project approval.
- Raw datasets are retained outside the Git repository.
- AI-2 review and approval remain pending.

## 6. Academic Research Data Sources

### 6.1 OpenAlex Source Information

| Property | Details |
|---|---|
| Source | OpenAlex |
| Content | Scholarly metadata |
| Language | Multilingual, including Arabic |
| Access | REST API and Data Snapshot |
| Format | JSON |
| Metadata License | CC0 1.0 |
| Source URL | https://openalex.org/ |
| API Base URL | https://api.openalex.org/ |
| Documentation | https://help.openalex.org/api/ |
| License URL | https://creativecommons.org/publicdomain/zero/1.0/ |
| Review Date | 2026-12-23 |

OpenAlex provides bibliographic metadata for academic
works, authors, journals, and scholarly citations.

The metadata is published under CC0 1.0.
Individual article abstracts and full-text content
may be subject to separate copyright restrictions.

### 6.2 API Experiment

Two API requests were performed to evaluate Arabic
academic research discovery in Islamic jurisprudence
and Egyptian law.

#### Experiment 1: Islamic Sharia

| Property | Result |
|---|---|
| Search Query | الشريعة الإسلامية |
| Language | ar |
| Work Type | article |
| Total Matching Results | 6973 |
| Retrieved Records | 10 |
| Database Response Time | 58 ms |
| Reported Request Cost | $0.001 |
| Authentication | No API key |
| Status | Successful |

Request URL:

https://api.openalex.org/works?search=الشريعة%20الإسلامية&filter=language:ar,type:article&per_page=10

Output File:

openalex_sharia_sample.json

#### Experiment 2: Egyptian Law

| Property | Result |
|---|---|
| Search Query | القانون المصري |
| Language | ar |
| Work Type | article |
| Total Matching Results | 4390 |
| Retrieved Records | 10 |
| Database Response Time | 89 ms |
| Reported Request Cost | $0.001 |
| Authentication | No API key |
| Status | Successful |

Request URL:

https://api.openalex.org/works?search=القانون%20المصري&filter=language:ar,type:article&per_page=10

Output File:

openalex_egyptian_law_sample.json

The initial API request failed due to an unsupported
utm_source parameter appended to the request URL.

The issue was resolved by removing the unsupported
parameter.

Both successful API responses were saved locally
as JSON files for validation.

Result counts and response times are specific to
the experiment date.

Reported response times represent database response
time rather than total network latency.

### 6.3 Local Dataset Validation

| Property | Sharia | Egyptian Law | Total |
|---|---:|---:|---:|
| Retrieved Records | 10 | 10 | 20 |
| OpenAlex IDs Available | 10 | 10 | 20 |
| Titles Available | 10 | 10 | 20 |
| DOIs Available | 10 | 10 | 20 |
| Authorship Information Available | 10 | 10 | 20 |
| Publication Years Available | 10 | 10 | 20 |
| Journal Information Available | 9 | 10 | 19 |
| Abstracts Available | 9 | 8 | 17 |
| Arabic Language Records | 10 | 10 | 20 |
| Open Access Records | 9 | 7 | 16 |
| Direct PDF URLs Available | 8 | 6 | 14 |
| has_fulltext Flag | 7 | 6 | 13 |
| Reported Content Licenses | 6 | 3 | 9 |

#### Additional Validation Results

| Check | Result |
|---|---|
| JSON Parsing | Passed |
| Total Unique OpenAlex IDs | 20 |
| Total Unique DOIs | 20 |
| Duplicate OpenAlex IDs | 0 |
| Duplicate DOIs | 0 |
| Top-level Fields per Work | 64 |
| Publication Year Range | 2000-2026 |
| Records Marked as Retracted | 0 |
| Missing Abstracts | 3 |
| Missing Journal Information | 1 |
| Unknown Content Licenses | 11 |

All retrieved records are classified as Arabic
articles by OpenAlex.

The sample contains twenty distinct academic
works according to their OpenAlex IDs and DOIs.

DOI validity and bibliographic accuracy require
independent verification.

### 6.4 Available Metadata Fields

Relevant fields include:

- id
- doi
- title
- display_name
- publication_year
- publication_date
- language
- type
- authorships
- primary_location
- open_access
- best_oa_location
- locations
- abstract_inverted_index
- cited_by_count
- referenced_works
- has_fulltext
- has_content
- content_urls
- is_retracted
- updated_date

Abstracts are provided using an inverted index.

Abstract text can be reconstructed using the
recorded word positions.

Missing abstracts must be represented as null.

The original API responses must be preserved
for source traceability.

### 6.5 Article License Assessment

| Reported License | Record Count |
|---|---:|
| CC BY | 1 |
| CC BY-NC | 7 |
| CC BY-NC-ND | 1 |
| Unknown / Null | 11 |
| Total | 20 |

Open access does not necessarily establish
unrestricted content reuse permission.

Publisher-specific licenses must be verified
before using article content.

Unknown license values must not be interpreted
as permission for unrestricted reuse.

CC BY-NC content requires compliance with
non-commercial restrictions.

CC BY-NC-ND content requires additional assessment
before distributing adapted materials.

The reported licenses have not yet been independently
verified against the original publisher pages.

Full-text URLs were identified, but PDF files
were not downloaded or independently validated
during this experiment.

### 6.6 License and Usage Assessment

| Usage | Assessment |
|---|---|
| Metadata License | CC0 1.0 |
| Metadata Storage | Permitted |
| Metadata Modification | Permitted |
| Metadata Redistribution | Permitted |
| Metadata Commercial Use | Permitted |
| Metadata Search Indexing | Permitted |
| Abstract Reuse | Subject to applicable rights |
| Full-text Storage | Publisher-specific |
| Full-text Redistribution | Publisher-specific |
| Full-text Embeddings | Pending compliance review |
| External LLM Processing of Content | Pending compliance review |

The OpenAlex metadata license must be distinguished
from the license of the underlying publication.

API access limits and service terms must be respected.

API keys must not be committed to GitHub.

### 6.7 Suitability for Argos-SIP

OpenAlex is a candidate primary source for academic
bibliographic metadata discovery.

Potential use cases:

- Identifying academic references.
- Matching citations to academic works.
- Verifying bibliographic metadata.
- Discovering DOI identifiers.
- Retrieving available abstracts.
- Identifying full-text locations.
- Identifying reported article licenses.
- Supporting academic citation verification.

Bibliographic metadata alone does not establish
whether a citation supports a research claim.

Claim verification requires relevant source
evidence and appropriate interpretation.

### 6.8 Coverage Limitations

- Complete coverage of Arabic academic publications
  has not been established.
- Some records contain missing abstracts or journal
  information.
- Some open-access records lack explicit content
  license information.
- Full-text links require accessibility verification.
- Search relevance requires additional evaluation.
- The twenty-record sample is a feasibility experiment,
  not a representative evaluation dataset.

### 6.9 Remaining Checks

- Cross-check DOI metadata through Crossref.
- Verify Egyptian academic publications against EKB.
- Confirm individual publisher licenses.
- Verify full-text availability.
- Confirm content reuse and RAG processing permissions.
- Academic Papers Schema prepared; AI-2 approval pending.
- Obtain AI-2 approval before production adoption.

### 6.10 References

- https://openalex.org/
- https://help.openalex.org/api/
- https://help.openalex.org/api/authentication/
- https://help.openalex.org/access/pricing/
- https://help.openalex.org/data/works/open-access/
- https://help.openalex.org/data/licenses/
- https://creativecommons.org/publicdomain/zero/1.0/

### 6.11 Crossref Source Information

| Property | Details |
|---|---|
| Source | Crossref |
| Content | Scholarly bibliographic metadata |
| Access | REST API |
| Format | JSON |
| Authentication | Not required for public API access |
| Metadata Rights | Generally Public Domain / CC0 |
| Abstract Rights | Publisher or author specific |
| Full-text Rights | Publisher specific |
| Source URL | https://www.crossref.org/ |
| API Base URL | https://api.crossref.org/ |
| Documentation | https://www.crossref.org/documentation/retrieve-metadata/rest-api/ |
| Review Date | 2026-12-23 |

Crossref provides scholarly metadata deposited
by publishers and other trusted sources.

Most bibliographic metadata can be reused without
restriction.

Abstracts and full-text publications may retain
publisher-specific or author-specific copyright
restrictions.

Crossref is proposed as a supplementary source
for DOI verification and bibliographic metadata
cross-checking.


### 6.12 Crossref API Experiment

Three academic works were selected from the
previous OpenAlex samples.

Individual DOI-based API requests were performed
using the Crossref REST API.

#### Selected Research Articles

| Title | DOI | Year |
|---|---|---:|
| إنسانية الشريعة الإسلامية | 10.52747/aqujssis.1.2.45 | 2021 |
| أسباب كسب الجنسية في القانون المصري | 10.21608/jlaw.2023.325208 | 2023 |
| الوصية الواجبة في القانون المصري | 10.21608/jlr.2017.30032 | 2017 |

#### API Requests

Request 1:

https://api.crossref.org/works/10.52747/aqujssis.1.2.45

Request 2:

https://api.crossref.org/works/10.21608/jlaw.2023.325208

Request 3:

https://api.crossref.org/works/10.21608/jlr.2017.30032

#### Experiment Results

| Property | Result |
|---|---|
| Total API Requests | 3 |
| Successful Requests | 3 |
| Failed Requests | 0 |
| Retrieved Records | 3 |
| Unique DOIs | 3 |
| Duplicate DOIs | 0 |
| JSON Parsing | Passed |
| API Authentication | Not required |
| Success Rate | 100% |

#### Output Files

- crossref_sample_01.json
- crossref_sample_02.json
- crossref_sample_03.json

The three API responses were successfully
retrieved and saved locally for comparison.


### 6.13 Crossref and OpenAlex Comparison

The Crossref records were matched to the
previous OpenAlex records using their DOIs.

| Field | Matched Records | Match Rate |
|---|---:|---:|
| DOI | 3/3 | 100% |
| Research Title | 3/3 | 100% |
| Author Names | 3/3 | 100% |
| Publication Year | 3/3 | 100% |
| Publication Date | 3/3 | 100% |
| Journal Name after normalization | 3/3 | 100% |
| Volume | 3/3 | 100% |
| Issue | 3/3 | 100% |
| Page Range | 3/3 | 100% |
| PDF URL | 3/3 | 100% |

Minor differences were detected in Arabic
journal names due to Arabic and Persian
character variants.

Arabic character normalization should be
applied during bibliographic matching while
preserving the original metadata.

#### Metadata Completeness Comparison

| Property | OpenAlex | Crossref |
|---|---:|---:|
| DOIs Available | 3 | 3 |
| Titles Available | 3 | 3 |
| Authors Available | 3 | 3 |
| Publication Years Available | 3 | 3 |
| Journal Information Available | 3 | 3 |
| Language Information Available | 3 | 2 |
| Abstracts Available | 2 | 1 |
| Reported Content Licenses | 1 | 0 |
| PDF Links Available | 3 | 3 |

The Crossref records confirmed all three DOIs
and the corresponding bibliographic metadata.

OpenAlex provided more complete language and
abstract information for this small sample.

The two sources are therefore complementary.

The sample is too small to support a general
conclusion about the accuracy or completeness
of either platform.


### 6.14 License and Full-text Link Assessment

| Article | OpenAlex License | Crossref License |
|---|---|---|
| إنسانية الشريعة الإسلامية | Unknown | Unknown |
| أسباب كسب الجنسية في القانون المصري | CC BY-NC | Unknown |
| الوصية الواجبة في القانون المصري | Unknown | Unknown |

No explicit content licenses were present in
the three Crossref responses.

Crossref provided full-text links for all
three selected articles.

The first record contained a link with an
intended application of text mining.

All three records contained links intended
for similarity checking.

These link classifications do not independently
establish unrestricted permission to download,
redistribute, or process the full text.

Publisher-specific licenses must be verified
before text ingestion or external LLM processing.

The CC BY-NC license reported by OpenAlex for
the Egyptian nationality article requires
verification against its publisher page.


### 6.15 Crossref Usage Assessment

| Usage | Assessment |
|---|---|
| Bibliographic Metadata Retrieval | Permitted |
| Metadata Storage | Generally permitted |
| Metadata Modification | Generally permitted |
| Metadata Redistribution | Generally permitted |
| Metadata Indexing | Generally permitted |
| DOI Verification | Supported |
| Citation Metadata Matching | Supported |
| Abstract Reuse | Subject to applicable rights |
| Full-text Reuse | Publisher-specific |
| Full-text Embeddings | Pending compliance review |
| External LLM Processing | Pending compliance review |


### 6.16 Suitability for Argos-SIP

Crossref is a candidate supplementary source
for academic reference verification.

Potential use cases include:

- DOI registry lookup.
- Academic reference validation.
- Bibliographic metadata cross-checking.
- Author and publication date verification.
- Journal name verification.
- Citation page range validation.
- Publisher identification.
- Discovery of available full-text links.

OpenAlex is proposed for initial academic
research discovery.

Crossref is proposed for subsequent DOI
and bibliographic metadata verification.

Agreement between Crossref and OpenAlex does
not prove that a citation supports a claim.

The two platforms may share underlying
metadata sources.

Publisher records and relevant textual
evidence remain necessary for final verification.


### 6.17 Remaining Checks

- Verify the original publisher pages.
- Review EKB article-specific terms.
- Confirm full-text licenses.
- Investigate discrepancies in license metadata.
- Evaluate a larger sample of academic references.
-  Review the proposed Academic Papers Schema with AI-2.
- Obtain AI-2 approval.


### 6.18 Crossref References

- https://www.crossref.org/
- https://api.crossref.org/
- https://www.crossref.org/documentation/retrieve-metadata/rest-api/
- https://www.crossref.org/documentation/retrieve-metadata/rest-api/rest-api-metadata-license-information/
- https://www.crossref.org/documentation/retrieve-metadata/rest-api/text-and-data-mining-for-members/

### 6.19 Egyptian Knowledge Bank (EKB)

| Property | Details |
|---|---|
| Source | Egyptian Knowledge Bank |
| Content | Academic journals and research publications |
| Language | Arabic and other languages |
| Access | Web-based journal platforms |
| Available Formats | HTML and PDF |
| License | Journal-specific and article-specific |
| Official URL | https://www.ekb.eg/ |
| Journals Portal | https://journals.ekb.eg/ |
| Review Date | 2026-12-23 |

EKB is a candidate source for accessing original
Egyptian academic research publications.

Its journal platforms can support publisher-level
verification of academic metadata and article
availability.

EKB must not be treated as a uniformly licensed
academic corpus.

Individual journal and article usage conditions
must be reviewed separately.


### 6.20 Journal License Verification Using DOAJ

Direct access to the selected EKB article pages
was unsuccessful during the review.

The Directory of Open Access Journals (DOAJ)
was therefore consulted as an additional source
of journal-level licensing information.

#### Journal 1: The Legal Journal

| Property | Details |
|---|---|
| Journal | المجلة القانونية |
| Online ISSN | 2682-468X |
| Journal URL | https://jlaw.journals.ekb.eg/ |
| DOAJ URL | https://doaj.org/toc/2682-468X |
| Reported Journal License | CC BY-NC |
| Open Access Start Year | 2017 |
| Author Retains Copyright | Yes |
| DOI Support | Confirmed |

#### Journal 2: Journal of Jurisprudential and Legal Research

| Property | Details |
|---|---|
| Journal | مجلة البحوث الفقهية والقانونية |
| Online ISSN | 2636-2805 |
| Journal URL | https://jlr.journals.ekb.eg/ |
| DOAJ URL | https://doaj.org/toc/2636-2805 |
| Reported Journal License | CC BY-NC |
| Open Access Start Year | 2018 |
| Author Retains Copyright | Yes |
| DOI Support | Confirmed |

Both DOAJ journal records report a CC BY-NC
license and indicate that authors retain their
copyright and publishing rights.

The exact license version was not established
during this review.


### 6.21 Article-Level License Comparison

#### Article 1: Causes of Acquiring Egyptian Nationality

| Property | Details |
|---|---|
| Title | أسباب كسب الجنسية في القانون المصري |
| Author | خديجة زايد راشد المكيمي |
| Publication Year | 2023 |
| DOI | 10.21608/jlaw.2023.325208 |
| Article URL | https://jlaw.journals.ekb.eg/article_325208.html |
| OpenAlex Reported License | CC BY-NC |
| Crossref Reported License | Not available |
| DOAJ Journal License | CC BY-NC |
| Journal Open Access Start Year | 2017 |
| Publisher Page Access | Unsuccessful |
| Article License Verification | Pending |

The license reported by OpenAlex is consistent
with the journal license listed in DOAJ.

The article was published after the journal's
reported open-access start year.

However, direct confirmation of the article-specific
license and applicable license version remains
pending.


#### Article 2: Obligatory Bequest in Egyptian Law

| Property | Details |
|---|---|
| Title | الوصية الواجبة في القانون المصري |
| Author | ماجد مطلق العازمي |
| Publication Year | 2017 |
| DOI | 10.21608/jlr.2017.30032 |
| Article URL | https://jlr.journals.ekb.eg/article_30032.html |
| OpenAlex Reported License | Not available |
| Crossref Reported License | Not available |
| DOAJ Journal License | CC BY-NC |
| Journal Open Access Start Year | 2018 |
| Publisher Page Access | Unsuccessful |
| Article License Verification | Unverified |

The article was published in 2017, before the
journal's reported open-access start year in 2018.

The current journal license must not be assumed
to apply retroactively to this article.

Explicit article-level licensing information
or permission from the relevant rights holder
is required before full-text RAG ingestion
or redistribution.


### 6.22 EKB License and Usage Assessment

| Usage | Assessment |
|---|---|
| Journal Discovery | Supported |
| Bibliographic Verification | Supported through available metadata |
| Full-text Availability | Article-specific |
| Local Full-text Storage | Subject to applicable rights |
| Full-text Redistribution | Subject to article-specific license |
| Commercial Use | Restricted where CC BY-NC applies |
| Search Indexing | Pending content compliance review |
| Embeddings | Pending content compliance review |
| External LLM Processing | Pending content compliance review |

Journal-level CC BY-NC licensing indicates
non-commercial reuse permissions for content
covered by the applicable license.

Attribution and other applicable license
conditions must be respected.

DOAJ licensing information provides supporting
evidence but does not replace article-specific
license verification.

Older publications require particular attention
because current journal licensing policies may
not apply to historical issues.


### 6.23 Proposed Academic Research Source Strategy

The following complementary source strategy
is proposed for Argos-SIP:

| Source | Proposed Role |
|---|---|
| OpenAlex | Academic research discovery |
| Crossref | DOI and bibliographic metadata verification |
| EKB | Original Egyptian publication access |
| DOAJ | Journal-level open-access and license verification |

Proposed retrieval workflow:

1. Extract the academic reference from the manuscript.
2. Search OpenAlex for matching scholarly works.
3. Identify the DOI and available metadata.
4. Cross-check the DOI using Crossref.
5. Locate the original publisher page.
6. Verify the article-specific license.
7. Retrieve permitted evidence.
8. Record the source location and license status.
9. Return evidence for academic review.

If a source cannot be accessed or its rights
cannot be established, the limitation must be
recorded rather than treated as successful
full-text retrieval.


### 6.24 EKB Review Status

- EKB article URLs: Identified.
- Publisher page accessibility: Unsuccessful.
- Journal-level DOAJ review: Completed.
- Journal-level licenses: Confirmed as reported by DOAJ.
- Article-level license verification: Pending.
- PDF content validation: Pending.
- Full-text RAG compliance: Pending.
- AI-2 approval: Pending.


### 6.25 EKB and DOAJ References

- https://www.ekb.eg/
- https://journals.ekb.eg/
- https://jlaw.journals.ekb.eg/
- https://jlr.journals.ekb.eg/
- https://doaj.org/toc/2682-468X
- https://doaj.org/toc/2636-2805
- https://doi.org/10.21608/jlaw.2023.325208
- https://doi.org/10.21608/jlr.2017.30032

### 6.26 Large-Scale OpenAlex Corpus Acquisition and Validation

- Target corpus size: 10,000–30,000 Arabic abstracts.
- Initial target: 10,000 candidate records.
- Acquisition method: Automated OpenAlex API requests.
- Output format: JSONL.
- Encoding: UTF-8.
- Evaluation date: 2026-12-23.

#### Acquisition Stages

| Stage | Result |
|---|---:|
| Pilot experiment | 20 |
| Initial corpus | 10000 |
| Records passing language screening | 6824 |
| Duplicate abstracts excluded after language screening | 10 |
| Records retained after initial preparation | 6814 |
| Additional accepted records collected | 3186 |
| Final candidate corpus | 10000 |

#### Automated Acquisition and Validation Scripts

- `scripts/da04/fetch_openalex.py`
- `scripts/da04/validate_openalex.py`
- `scripts/da04/audit_openalex_language.py`
- `scripts/da04/prepare_openalex_candidates.py`
- `scripts/da04/refill_openalex.py`

The acquisition pipeline uses OpenAlex topic identifiers,
Arabic language metadata, article-type filtering, abstract
availability filtering, and cursor-based pagination.

API credentials are entered at runtime and must not be
stored in the repository.

The refill script supports incremental output, duplicate
prevention, and automatic connection retries.

#### Topic-Based Acquisition Filters

| Category | OpenAlex Topic IDs |
|---|---|
| Sharia | T13646, T13815, T10794, T11365 |
| Law | T13096, T14493, T13376, T13842, T12767, T12895, T12339 |
| Language | ar |
| Work Type | article |
| Abstract Availability | Required |
| Pagination | Cursor-based |

Topic-based filtering supports automated
candidate discovery but does not guarantee
topical relevance.

Manual relevance evaluation remains pending.

#### Language Screening

The proposed screening criteria are:

- Minimum Arabic-script letter ratio: 60%.
- Minimum Arabic-script letters per abstract: 40.
- Non-empty title and abstract.
- Exclusion of retracted works.

Language screening is applied before accepting new
records into the filtered candidate corpus.

The screening criteria are heuristic and do not replace
manual linguistic and topical relevance evaluation.

The earlier restricted Unicode-range check flagged
30 records in the final corpus, while the broader
Unicode-based screening accepted all 10000 records.
This difference requires targeted linguistic review.

#### Final Candidate Corpus

| Property | Result |
|---|---|
| File Name | openalex_corpus_arabic_candidates.jsonl |
| Format | JSONL |
| Encoding | UTF-8 |
| File Size | 51172226 bytes |
| Total Records | 10000 |
| Sharia Candidate Records | 5000 |
| Law Candidate Records | 5000 |
| Invalid JSON Lines | 0 |
| Empty Titles | 0 |
| Empty Abstracts | 0 |
| Duplicate Record IDs | 0 |
| Duplicate OpenAlex IDs | 0 |
| Duplicate DOIs | 0 |
| Duplicate Abstracts | 0 |
| Repeated Titles (additional occurrences) | 20 |
| Missing DOIs | 1584 |
| Retracted Works | 0 |
| Missing Required Fields | 0 |
| Passed Arabic Screening | 10000 |
| Failed Arabic Screening | 0 |
| Open Access Records | 8442 |
| Available PDF Links | 6752 |
| Records with DOI Prefix 10.21608 | 2372 |

SHA-256:

`452c4bb6aa2ede02d27de33c24debdc647f3d000b98ace945359cd84b64d6d09`

#### Reported Article Content License Distribution

| Reported License | Records |
|---|---:|
| CC BY | 2505 |
| CC BY-NC | 1987 |
| CC BY-NC-SA | 103 |
| CC BY-NC-ND | 601 |
| CC BY-SA | 153 |
| CC BY-ND | 10 |
| Public Domain | 8 |
| Other OA | 3 |
| Not Reported | 4630 |
| Total | 10000 |

#### License and Rights Assessment

| Property | Result |
|---|---|
| Metadata License | CC0 |
| Records with Verified Abstract License | 0 |
| Records with Unverified Rights | 10000 |
| Production Ingestion | Pending |
| Public Redistribution | Not approved |
| Embedding Generation | Pending compliance review |
| External LLM Processing | Pending compliance review |
| AI-2 Approval | Pending |

Reported article licenses must not automatically
be treated as verified licenses for reconstructed abstracts.

Open-access status and PDF availability do not establish
unrestricted content reuse rights.

#### Remaining Limitations

- Manual topical relevance review is pending.
- The topic-based categories are candidate classifications.
- Repeated titles require bibliographic review.
- Records without DOI require alternative matching methods.
- Article-level and abstract-level rights require verification.
- The proposed Academic Papers Schema requires AI-2 approval.

#### Evaluation Status

The initial quantitative target of 10000 candidate
abstracts has been achieved.

Structural validation, identifier deduplication,
abstract deduplication, and heuristic Arabic language
screening have been completed.

The corpus is retained locally outside the Git repository.
Production adoption and content redistribution remain
pending until the remaining review requirements are met.

#### AI-Assisted Topical Relevance Evaluation

| Property | Details |
|---|---|
| Sampling Script | scripts/da04/prepare_openalex_relevance_sample.py |
| Validation Script | scripts/da04/validate_openalex_relevance.py |
| Candidate Corpus Size | 10000 |
| Sample Size | 40 |
| Sample Percentage | 0.4% |
| Sampling Method | Stratified random sampling |
| Random Seed | 42 |
| Sharia Sample | 20 |
| Law Sample | 20 |
| Review Method | AI-assisted title and abstract evaluation |
| Review Date | 2026-12-24 |

#### Relevance Results

| Classification | Sharia | Law | Total |
|---|---:|---:|---:|
| Relevant | 9 | 17 | 26 |
| Partially Relevant | 5 | 2 | 7 |
| Irrelevant | 4 | 0 | 4 |
| Unclear | 2 | 1 | 3 |
| Total | 20 | 20 | 40 |

| Metric | Result |
|---|---:|
| Overall Relevance | 65% |
| Relevant or Partially Relevant | 82.5% |
| Sharia Relevance | 45% |
| Law Relevance | 85% |

#### Observed Limitations

- Some Sharia candidates concern unrelated political
  and historical topics.
- Some records contain incomplete or corrupted abstracts.
- Non-Arabic content written in Arabic script may
  pass the current language screening.
- Some records contain website boilerplate.
- Cross-category academic topics require further review.
- Sharia topic filtering requires additional refinement.

#### Evaluation Decision

The AI-assisted pilot relevance evaluation has
been completed successfully for all 40 sampled records.

The results indicate that automated topic and
language filtering alone are insufficient for
final corpus approval.

The sample is exploratory and does not establish
the relevance of the entire 10000-record corpus.

Independent domain-expert review and additional
filter refinement remain recommended.

The original candidate corpus remains unchanged.

Abstract rights verification and production
ingestion approval remain pending.

#### Output Report

openalex_relevance_report.json

### 6.27 Crossref EKB Reproducible Acquisition and Validation

| Property | Details |
|---|---|
| Script | scripts/da04/fetch_crossref.py |
| Source | Crossref REST API |
| DOI Prefix | 10.21608 |
| Experiment Type | Metadata pilot |
| Authentication | Not required |
| Successful Queries | 4 |
| Failed Queries | 0 |
| Total Retrieved Records | 198 |
| Unique Records | 195 |
| Duplicate Hits Removed | 3 |
| Duplicate Output DOIs | 0 |
| Missing DOI Hits | 0 |
| Unexpected Prefix Hits | 0 |
| Empty Titles | 0 |
| Records with Abstracts | 97 |
| Records without Abstracts | 98 |
| Arabic-looking Titles | 172 |
| Arabic-looking Abstracts | 72 |
| Records with Reported License URLs | 0 |
| Records without Reported License URLs | 195 |
| Full-text Links Reported | 169 |
| Output Format | JSONL |
| Output File Size | 229904 bytes |
| SHA-256 | 4c576d6ece50aeaf62c3c0fcb5d8c659776b906a97c02d2f44b276db3bb1ced3 |
| Abstract Text Saved | No |
| Full Text Downloaded | No |
| Production Ingestion | Not approved |
| Review Date | 2026-12-24 |

#### Acquisition Method

API Endpoint:
https://api.crossref.org/prefixes/10.21608/works

The acquisition script queries Crossref using the
EKB-associated DOI prefix and journal-article filter.

Two Arabic bibliographic search queries were used.

Each query was executed in two modes:

- General bibliographic search.
- Search restricted to records containing abstracts.

A maximum of 50 records per query was requested.

#### Query Results

| Category | Query Mode | Matching Results | Retrieved |
|---|---|---:|---:|
| Sharia | General | 10509 | 50 |
| Sharia | Has Abstract | 195 | 48 |
| Law | General | 6512 | 50 |
| Law | Has Abstract | 92 | 50 |

The search result counts may overlap and must not
be combined as a unique corpus size.

Search results require manual topical relevance
evaluation.

The pilot uses abstract-targeted queries and is
not representative of overall abstract availability
across EKB publications.

#### Language Distribution

| Language Metadata | Records |
|---|---:|
| Arabic | 194 |
| English | 1 |
| Total | 195 |

Arabic script screening identified 172 titles
and 72 abstracts as likely Arabic.

Language metadata and script-based screening
are distinct validation methods.

Script-based screening does not independently
establish linguistic quality or topical relevance.

#### Comparison with OpenAlex

| Property | Result |
|---|---:|
| OpenAlex Candidate Corpus | 10000 |
| Crossref Unique Metadata Records | 195 |
| DOI Overlap with OpenAlex | 14 |
| DOIs Not Found in OpenAlex Corpus | 181 |

The comparison was performed using normalized DOIs.

Crossref identified additional candidate academic
works that were not found by DOI in the existing
OpenAlex corpus.

These records are supplementary metadata candidates.

They have not been merged into the OpenAlex
abstract corpus.

The absence of a DOI match does not independently
establish that a publication is unique across
all metadata sources.

#### License and Rights Assessment

No explicit license URLs were reported for the
195 unique Crossref records.

The absence of license metadata does not establish
either permission or prohibition of content reuse.

Publisher-level and article-level rights require
independent verification.

Abstract availability and full-text links do not
constitute redistribution or processing permission.

The script retained bibliographic metadata and
abstract availability indicators only.

No abstract texts or full-text publications
were saved by this pilot.

#### Output Files

- crossref_ekb_candidates.jsonl
- crossref_validation_report.json

#### Final Assessment

- Scripted Crossref metadata acquisition completed.
- All four API queries executed successfully.
- DOI prefix validation passed.
- Output DOI deduplication completed successfully.
- DOI comparison against OpenAlex completed.
- Crossref is suitable as a candidate supplementary
  bibliographic and DOI verification source.
- Abstract availability varies across records.
- Article-level license verification remains pending.
- Duplicate query hits retain the first retrieved
  metadata record.
- Topic and language relevance require further review.
- Abstract ingestion and redistribution are not approved.
- Raw datasets remain outside the Git repository.
- AI-2 review and approval remain pending.

### 6.28 EKB Acquisition Strategy and Automation Decision

#### Source Selection Decision

The Egyptian Knowledge Bank (EKB) is selected as
a candidate publisher-level reference source for
Egyptian academic research publications.

Automated academic research discovery is implemented
through the OpenAlex and Crossref APIs.

EKB is not treated as a uniformly licensed corpus.

#### Acquisition Methods

| Source | Acquisition Method | Status |
|---|---|---|
| OpenAlex | REST API | Implemented and tested |
| Crossref | REST API using DOI prefix 10.21608 | Implemented and tested |
| EKB | Publisher-level article access | Restricted pending review |
| DOAJ | Journal-level licensing reference | Reviewed |
| Direct EKB Bulk Download | Not implemented | Permission unverified |

#### Available EKB-related Candidates

| Property | Result |
|---|---:|
| OpenAlex Candidate Abstract Corpus | 10000 |
| OpenAlex Records with EKB-associated DOI Prefix | 2372 |
| Crossref EKB-prefix Metadata Records | 195 |
| Crossref DOI Overlap with OpenAlex | 14 |
| Crossref DOIs Not Found in OpenAlex | 181 |

The DOI prefix is used as an indicator of
EKB-associated publications.

It does not independently establish article
availability, topical relevance, or usage rights.

Crossref metadata candidates have not been merged
into the OpenAlex abstract corpus.

#### Implemented Acquisition Scripts

- scripts/da04/fetch_openalex.py
- scripts/da04/validate_openalex.py
- scripts/da04/audit_openalex_language.py
- scripts/da04/prepare_openalex_candidates.py
- scripts/da04/refill_openalex.py
- scripts/da04/fetch_crossref.py

These scripts support automated discovery,
metadata retrieval, Arabic language screening,
structural validation, and DOI deduplication.

#### EKB Retrieval Workflow

1. Discover academic research through OpenAlex.
2. Retrieve supplementary metadata through Crossref.
3. Normalize and compare DOI identifiers.
4. Identify EKB-associated publications.
5. Locate the original publisher article page.
6. Review DOAJ journal-level licensing information.
7. Verify the article-specific license and version.
8. Record applicable usage restrictions.
9. Retrieve article content only when authorized.
10. Submit eligible content for AI-2 review.

#### Direct EKB Scraping Decision

A separate bulk EKB scraping script is not
implemented at this stage.

Reasons:

- Publisher-specific access conditions vary.
- Direct bulk acquisition permission has not
  been established.
- An authorized EKB bulk download API has not
  been confirmed.
- Selected publisher article pages were inaccessible
  during the previous review.
- Academic content may have article-specific
  copyright restrictions.
- Existing OpenAlex and Crossref scripts already
  support automated candidate discovery.

This decision does not establish that all automated
EKB access is prohibited.

Authorized direct retrieval may be implemented
after applicable access conditions and permissions
have been verified.

#### Content Usage Policy

| Usage | Project Decision |
|---|---|
| Bibliographic Metadata Retrieval | Supported subject to source terms |
| DOI Verification | Supported |
| Journal Discovery | Supported |
| Abstract Availability Assessment | Supported |
| Direct PDF Bulk Download | Deferred |
| Abstract Redistribution | Pending rights verification |
| Full-text Redistribution | Pending rights verification |
| Similarity Corpus Production Use | Pending rights verification |
| Embeddings | Pending compliance review |
| External LLM Processing | Pending compliance review |

Public accessibility does not independently
establish permission to redistribute or process
academic content.

Journal-level license information is supporting
evidence and must not automatically be applied
to every historical article.

#### Relationship with DA-01

DA-01 provides a separate set of sample academic
PDFs and gold-set candidate papers for team testing.

The DA-01 paper list may be used as a supplementary
reference for future source discovery and evaluation.

DA-01 samples are not automatically incorporated
into the DA-04 similarity corpus.

A separate matching script is not required for
the current DA-04 source study.

#### Final Decision

- OpenAlex is the primary candidate source for
  academic abstract discovery.
- Crossref is a supplementary metadata and DOI
  verification source.
- EKB is the original publisher-level reference
  source for relevant Egyptian publications.
- DOAJ is a supplementary journal-level licensing
  reference.
- Automated candidate discovery has been implemented
  and tested.
- Direct automated full-text acquisition remains
  deferred pending permission verification.
- Manual topical relevance evaluation remains pending.
- Article-level and abstract rights verification
  remain pending.
- Production ingestion requires AI-2 review
  and approval.

#### References

- https://www.ekb.eg/
- https://journals.ekb.eg/
- https://openalex.org/
- https://www.crossref.org/documentation/retrieve-metadata/rest-api/
- https://api.crossref.org/prefixes/10.21608/works
- https://doaj.org/terms/
- https://doaj.org/apply/copyright-and-licensing/

Review Date: 2026-12-24.

## 7. Proposed Data Schemas

### 7.1 Quran Schema

- Proposed Format: JSONL
- Record Granularity: One record per ayah
- Primary Source: Tanzil Project
- Selected Edition: Simple 1.1
- Selected Variant: With marks
- Metadata Source: Tanzil Quran Metadata 1.0
- Status: Pending AI-2 approval

| Field | Data Type | Required | Description |
|---|---|---|---|
| record_id | String | Yes | Unique source-specific verse identifier |
| surah_id | Integer | Yes | Surah number |
| surah_name | String | No | Arabic surah name from metadata |
| surah_name_en | String | No | English surah name |
| ayah_id | Integer | Yes | Ayah number within the surah |
| text | String | Yes | Original unmodified Quran text |
| language | String | Yes | Arabic language code |
| source | String | Yes | Tanzil Project |
| source_url | String | Yes | Official Quran text source URL |
| edition | String | Yes | Quran text edition |
| version | String | Yes | Quran text release version |
| text_variant | String | Yes | Selected marks configuration |
| license | String | Yes | Quran text license |
| license_url | String | Yes | Official Quran text license URL |
| copyright_notice | String | Yes | Original Tanzil copyright notice |
| metadata_source | String | No | Metadata provider |
| metadata_source_url | String | No | Official metadata source URL |
| metadata_version | String | No | Metadata release version |
| metadata_license | String | No | Separately verified metadata license |
| rights_status | String | Yes | Use-specific rights assessment |
| validation_status | String | Yes | Record validation status |
| retrieved_at | String | Yes | Source acquisition timestamp |

#### Unique Identifier Strategy

Unique key:

(source, edition, version, text_variant, surah_id, ayah_id)

#### Processing Requirements

- Preserve the original Quran text without modification.
- Preserve surah and ayah identifiers.
- Retain source attribution and copyright notices.
- Maintain source edition and variant information.
- Keep Quran text and metadata licensing separate.
- Represent unavailable or unverified metadata as null.
- Enrich verse records only with verified metadata
  and applicable usage permission.
- Obtain AI-2 approval before production integration.

### 7.2 Hadith Schema

- Proposed Format: JSONL
- Status: Pending AI-2 approval

| Field | Data Type | Required | Description |
|---|---|---|---|
| record_id | String | Yes | Unique record identifier |
| source_id | String | Yes | Original source identifier |
| title | String | No | Hadith title |
| text | String | Yes | Original hadith text |
| text_normalized | String | No | Text variant for search |
| collection | String | No | Hadith collection name |
| book | String | No | Book within the collection |
| hadith_number | String | No | Collection-specific number |
| numbering_system | String | No | Reference numbering system |
| grade | String | No | Authenticity grade |
| grade_source | String | No | Source of authenticity grade |
| takhrij | String | No | Hadith attribution |
| explanation | String | No | Hadith explanation |
| source | String | Yes | Dataset provider |
| source_url | String | Yes | Source URL |
| version | String | No | Dataset version |
| database_license | String | No | Database license |
| content_license | String | No | Content license |
| database_license_url | String | No | Database license reference |
| content_license_url | String | No | Content license reference |
| upstream_source | String | No | Original data provider |
| upstream_source_url | String | No | Original provider URL |
| rights_status | String | Yes | Use-specific rights assessment |
| validation_status | String | Yes | Data validation status |
| retrieved_at | String | Yes | Source acquisition timestamp |

Unique key: record_id

For Open-Hadith-Data, record identifiers must
include the source, collection, and source ID.

Preserve the original diacritized text for display
and citation.

Use the non-diacritized variant for search.

Missing information must be represented as null
rather than inferred.

The collection field is required for Open-Hadith-Data
records but may be null for supplementary sources
where the collection is not identified.

Declared downstream licenses must be distinguished
from verified upstream content rights.

The JSONL schema is proposed but dataset conversion
and production ingestion have not been completed.

### 7.3 Egyptian Legal Data Schema

- Proposed Format: JSONL
- Record Granularity: One legal article per law version
- Status: Pending AI-2 approval

| Field | Data Type | Required | Description |
|---|---|---|---|
| record_id | String | Yes | Unique legal record identifier |
| law_id | String | Yes | Stable law identifier |
| version_id | String | Yes | Identifier of the specific law version |
| country | String | Yes | Jurisdiction of the law |
| document_type | String | Yes | Law, constitution, regulation, or decree |
| law_name | String | Yes | Official law or document title |
| law_number | String | No | Official law number |
| year | Integer | Yes | Original enactment year |
| section_type | String | Yes | Issuance provisions or substantive law |
| chapter | String | No | Chapter or section title |
| article_number | String | Yes | Article identifier |
| text | String | Yes | Original legal article text |
| text_normalized | String | No | Search-oriented text variant |
| publication_date | Date | No | Official publication date |
| effective_date | Date | No | Date the provision enters into force |
| amendment_date | Date | No | Documented amendment date |
| version_date | Date | No | Date of the consolidated version |
| legal_status | String | Yes | Active, repealed, future-effective, or unknown |
| source | String | Yes | Dataset or document provider |
| source_url | String | No | Original document URL |
| source_id | String | No | Original provider record identifier |
| source_locator | String | No | Page, section, or original text location |
| license | String | No | Applicable license or rights status |
| license_url | String | No | License or usage terms URL |
| rights_status | String | Yes | Verified, pending, or restricted |
| token_count | Integer | No | Model-specific token count |
| retrieval_date | Date | Yes | Date the source was retrieved |

#### Unique Keys

- Primary key: record_id
- Law identifier: law_id
- Version identifier: version_id

Each article record must be uniquely identified
within its jurisdiction, law version, and section.

Article numbers must be stored as strings to
support identifiers such as repeated or
supplementary articles.

#### Data Handling Rules

- Preserve original legal text.
- Retain the complete source document.
- Distinguish issuance provisions from substantive
  legal articles.
- Preserve historical and amended versions separately.
- Do not assume that published laws are currently
  effective.
- Represent unknown information as null.
- Use unknown for unverified legal status.
- Recalculate token counts using the selected tokenizer.
- Retain source attribution and licensing information.
- Exclude records from production ingestion until
  applicable usage permissions are confirmed.

### 7.4 Fiqh Schema

- Proposed Format: JSONL
- Record Granularity: Passage-level
- Status: Pending AI-2 approval

| Field | Data Type | Required | Description |
|---|---|---|---|
| record_id | String | Yes | Unique passage identifier |
| book_id | String | Yes | OpenITI book URI |
| version_id | String | Yes | OpenITI digital version URI |
| source_id | String | No | Original digital library identifier |
| title | String | Yes | Original Arabic book title |
| author | String | No | Verified passage author |
| book_author | String | Yes | Main author of the work |
| author_death_year_ah | Integer | No | Passage author's death year |
| school | String | Yes | School of jurisprudence |
| contribution_type | String | No | Original text, commentary, continuation, or editorial content |
| editor | String | No | Edition editor |
| publisher | String | No | Edition publisher |
| publication_year | String | No | Publication year |
| edition | String | No | Edition information |
| volume | Integer | No | Source volume number |
| page_start | String | No | Original starting page label |
| page_end | String | No | Original ending page label |
| page_markers | Array of Strings | No | Original OpenITI page markers |
| chapter | String | No | Chapter title |
| section | String | No | Section or subsection title |
| section_path | Array of Strings | No | Hierarchical section path |
| passage_index | Integer | Yes | Sequential passage index within the version |
| source_char_start | Integer | Yes | Starting character offset in the decoded source file |
| source_char_end | Integer | Yes | Exclusive ending character offset |
| text | String | Yes | Original passage text |
| text_normalized | String | No | Normalized text for search |
| source | String | Yes | Dataset provider |
| source_url | String | Yes | Digital source URL |
| upstream_source | String | No | Original digital library |
| upstream_source_url | String | No | Original source URL |
| corpus_release | String | Yes | OpenITI release version |
| source_checksum | String | No | SHA-256 of the original source file |
| license | String | Yes | Declared corpus license |
| license_url | String | Yes | Applicable license URL |
| rights_status | String | Yes | Rights assessment status |
| validation_status | String | Yes | Data validation status |

Unique key: record_id

The proposed record identifier format is:

openiti:{version_id}:{passage_index}

Character offsets must be measured against the
unchanged UTF-8 decoded source file, with a
zero-based start and an exclusive end offset.

#### Processing Requirements

- Preserve the original source file without modification.
- Preserve original page markers and section headings.
- Extract author, title, edition, and source metadata.
- Segment texts into logically coherent passages.
- Maintain chapter and section hierarchy.
- Preserve original Arabic text for citations.
- Generate normalized text separately for search.
- Maintain traceability to the original digital version.
- Do not assume that page labels are unique.
- Retain page numbering anomalies for manual review.
- Separate original authorship from later continuations.
- Exclude content with unresolved rights from ingestion.
- Represent unknown optional values as null.
- Do not infer missing edition or authorship information.

#### Proposed School Values

- Hanafi
- Maliki
- Shafii
- Hanbali

#### Proposed Rights Status Values

- pending
- restricted
- cleared

#### Proposed Validation Status Values

- pending
- passed
- needs_review
- failed

All schema fields, segmentation rules, and
record identifier conventions remain subject
to AI-2 approval.

### 7.5 Academic Papers Schema

- Proposed Format: JSONL
- Record Granularity: One record per academic work
- Primary Metadata Source: OpenAlex
- Supplementary Metadata Source: Crossref
- Publisher Access Source: EKB
- Journal License Verification Source: DOAJ
- Status: Pending AI-2 approval

| Field | Data Type | Required | Description |
|---|---|---|---|
| record_id | String | Yes | Unique academic work identifier |
| openalex_id | String | No | Original OpenAlex work identifier |
| doi | String | No | Normalized Digital Object Identifier |
| title | String | Yes | Original research title |
| title_normalized | String | No | Normalized title for reference matching |
| authors | Array of Objects | No | Author names and available identifiers |
| journal | String | No | Original journal name |
| journal_normalized | String | No | Normalized journal name |
| issn | Array of Strings | No | Journal ISSN identifiers |
| publisher | String | No | Academic publisher |
| publication_year | Integer | No | Year of publication |
| publication_date | String | No | Publication date in ISO 8601 format |
| publication_date_precision | String | No | Year, month, or day precision |
| volume | String | No | Journal volume |
| issue | String | No | Journal issue |
| first_page | String | No | First published page |
| last_page | String | No | Last published page |
| language | String | No | Language code |
| category | String | No | Candidate research category |
| work_type | String | No | Normalized academic work type |
| abstract | String | No | Original or reconstructed abstract |
| abstract_source | String | No | Source of the abstract |
| keywords | Array of Strings | No | Available research keywords |
| referenced_works | Array of Strings | No | Identifiers of referenced works |
| cited_by_count | Integer | No | Citation count reported by the source |
| is_retracted | Boolean | No | Reported retraction status |
| is_open_access | Boolean | No | Reported open-access status |
| oa_status | String | No | Open-access classification |
| landing_page_url | String | No | Original article landing page |
| full_text_url | String | No | Available full-text URL |
| full_text_format | String | No | Available full-text format |
| full_text_status | String | Yes | Full-text availability and access status |
| source | String | Yes | Primary metadata provider |
| source_url | String | Yes | Primary source record URL |
| crossref_url | String | No | Crossref DOI record URL |
| publisher_url | String | No | Original publisher article URL |
| metadata_license | String | No | Applicable bibliographic metadata license |
| metadata_license_url | String | No | Metadata license reference |
| journal_license | String | No | Reported journal-level license |
| abstract_license | String | No | Applicable abstract license |
| abstract_license_url | String | No | Abstract license evidence URL |
| content_license | String | No | Reported article-specific content license |
| content_license_url | String | No | Article-specific license reference |
| license_evidence_url | String | No | Source supporting the license assessment |
| license_verification_status | String | Yes | Article-level license verification status |
| rights_status | String | Yes | Content reuse assessment |
| validation_status | String | Yes | Bibliographic validation status |
| source_records | Array of Objects | Yes | Supporting metadata records and provenance |
| retrieved_at | String | Yes | Metadata retrieval timestamp |
| updated_at | String | No | Source metadata update timestamp |

#### Authors Object Structure

| Field | Data Type | Required |
|---|---|---|
| name | String | Yes |
| normalized_name | String | No |
| openalex_author_id | String | No |
| orcid | String | No |
| affiliation | Array of Strings | No |
| author_position | Integer | No |

#### Source Records Object Structure

| Field | Data Type | Required |
|---|---|---|
| provider | String | Yes |
| source_id | String | No |
| source_url | String | Yes |
| retrieved_at | String | Yes |
| license | String | No |
| verified_fields | Array of Strings | No |

#### Unique Identifier Strategy

Unique key: record_id

The preferred identifier is the normalized DOI.

When a DOI is available:

doi:{normalized_doi}

When a DOI is unavailable, use the OpenAlex ID:

openalex:{openalex_work_id}

When neither identifier is available, a stable
provider-specific identifier or generated UUID
must be used.

At least one reliable source identifier must
be retained.

Records with the same normalized DOI should be
matched before creating duplicate academic
work records.

Potential matches without a DOI should be reviewed
using the normalized title, authors, publication
year, and journal information.

#### Proposed Full-text Status Values

- not_checked
- link_available
- text_available
- unavailable
- restricted
- access_failed

The presence of a full-text URL must not be
treated as confirmation that the text was
successfully retrieved.

#### Proposed License Verification Status Values

- unverified
- journal_level_only
- article_level_verified
- conflicting_information

#### Proposed Rights Status Values

- pending
- cleared
- restricted

The cleared status must apply only to a defined
and documented intended use.

An open-access flag must not automatically
result in a cleared rights status.

#### Proposed Validation Status Values

- pending
- passed
- needs_review
- failed

#### Processing and Validation Requirements

- Preserve original Arabic titles and author names.
- Generate normalized values separately.
- Normalize DOI values before metadata matching.
- Preserve metadata from all contributing sources.
- Identify and document conflicting metadata.
- Cross-check DOI records using Crossref.
- Verify publisher information where available.
- Reconstruct OpenAlex abstracts from their inverted
  indexes when available and permitted.
- Preserve missing optional values as null.
- Preserve original citation and page information.
- Track article retraction and correction status.
- Distinguish metadata licenses from content licenses.
- Distinguish journal-level and article-level licenses.
- Verify rights before full-text ingestion.
- Do not infer unrestricted usage from open access.
- Do not store API keys within dataset records.
- Record the original retrieval date.

#### Academic Evidence Integration

Academic bibliographic records must be separated
from full-text evidence passages.

When full-text processing is permitted, each
evidence passage should reference its parent
academic record.

Proposed passage-level fields:

| Field | Data Type | Required |
|---|---|---|
| evidence_id | String | Yes |
| record_id | String | Yes |
| text | String | Yes |
| text_normalized | String | No |
| page_start | String | No |
| page_end | String | No |
| section | String | No |
| passage_index | Integer | Yes |
| source_url | String | Yes |
| source_checksum | String | No |
| content_license | String | No |
| rights_status | String | Yes |

The passage-level structure enables evidence
retrieval while preserving traceability to
the original academic publication.

Only content cleared for the intended use
should be included in the RAG ingestion pipeline.

The final schema, identifier strategy, field
requirements, and passage segmentation rules
remain subject to AI-2 approval.

#### Example Academic Record

```json
{
  "record_id": "doi:10.21608/jlaw.2023.325208",
  "openalex_id": "W4388612678",
  "doi": "10.21608/jlaw.2023.325208",
  "title": "أسباب كسب الجنسية في القانون المصري",
  "authors": [
    {
      "name": "خديجة زايد راشد المكيمي"
    }
  ],
  "journal": "المجلة القانونية",
  "publication_year": 2023,
  "publication_date": "2023-11-01",
  "publication_date_precision": "day",
  "volume": "18",
  "issue": "4",
  "first_page": "1779",
  "last_page": "1802",
  "language": "ar",
  "category": null,
  "abstract_license": null,
  "abstract_license_url": null,
  "work_type": "journal-article",
  "is_retracted": false,
  "is_open_access": true,
  "oa_status": "gold",
  "full_text_status": "access_failed",
  "source": "OpenAlex",
  "source_url": "https://openalex.org/W4388612678",
  "crossref_url": "https://api.crossref.org/works/10.21608/jlaw.2023.325208",
  "publisher_url": "https://jlaw.journals.ekb.eg/article_325208.html",
  "metadata_license": "CC0-1.0",
  "journal_license": "CC BY-NC",
  "content_license": "CC BY-NC",
  "content_license_url": null,
  "license_evidence_url": "https://doaj.org/toc/2682-468X",
  "license_verification_status": "journal_level_only",
  "rights_status": "pending",
  "validation_status": "passed",
  "source_records": [
    {
      "provider": "OpenAlex",
      "source_id": "W4388612678",
      "source_url": "https://openalex.org/W4388612678",
      "retrieved_at": "2026-12-23"
    },
    {
      "provider": "Crossref",
      "source_id": "10.21608/jlaw.2023.325208",
      "source_url": "https://api.crossref.org/works/10.21608/jlaw.2023.325208",
      "retrieved_at": "2026-12-23"
    }
  ],
  "retrieved_at": "2026-12-23"
}
```

### 7.6 OpenITI Catalog Schema

- Proposed Format: JSONL
- Record Granularity: One digital version
- Status: Pending AI-2 approval

| Field | Data Type | Required | Description |
|---|---|---|---|
| version_uri | String | Yes | Unique OpenITI digital version identifier |
| book_uri | String | No | Identifier of the underlying book |
| title_ar | String | No | Original Arabic title |
| title_lat | String | No | Transliterated title |
| author_ar | String | No | Original Arabic author name |
| author_lat | String | No | Transliterated author name |
| source_date | String | No | Original OpenITI catalog date |
| author_death_year_ah | Integer | No | Independently verified author death year |
| language | String | Yes | Original catalog language code |
| version_status | String | No | Primary or secondary version |
| edition_info | String | No | Original edition information |
| source_url | String | Yes | Official catalog source |
| corpus_release | String | Yes | OpenITI release version |
| metadata_license | String | No | Applicable metadata license |
| rights_status | String | Yes | Rights assessment status |
| validation_status | String | Yes | Record validation status |

Unique key: version_uri

The original catalog date must be preserved
without assuming it represents a verified
author death year.

Missing metadata must be represented as null.

Catalog records must remain separate from
full-text jurisprudence passages.

## 8. Risks and Limitations

| Risk ID | Description | Severity | Mitigation | Status |
|---|---|---|---|---|
| QUR-LIC-01 | Quran metadata-specific rights remain unverified | High | Verify metadata permissions separately from Quran text | Open |
| QUR-TXT-01 | Quran text modification may violate publisher conditions | High | Preserve the original text and copyright notice | Open |
| HAD-LIC-01 | Unverified upstream rights for Open-Hadith-Data | High | Obtain permission or identify a clearly licensed alternative | Open |
| HAD-LIC-02 | HadeethEnc Arabic content reuse permissions require review | High | Verify publisher-specific terms for the intended use | Open |
| HAD-COV-01 | Collection completeness and numbering remain unverified | High | Compare with authoritative hadith editions | Open |
| LAW-LIC-01 | Unverified upstream rights for the 479-record dataset | High | Verify original sources and applicable rights | Open |
| LAW-VER-01 | Outdated or future-effective legal versions | High | Verify amendments and effective dates | Open |
| LAW-DQ-01 | Duplicate legal texts under different titles | Medium | Review duplicates before data cleaning | Open |
| LAW-TOK-01 | Unverified token counting method | Medium | Recalculate using the selected tokenizer | Open |
| LAW-ACC-01 | WIPO Lex restrictions on bulk extraction | High | Restrict use to permitted reference verification | Open |
| FIQH-LIC-01 | Upstream redistribution rights remain unverified | High | Verify digital source and edition-specific permissions | Open |
| FIQH-LIC-02 | OpenITI non-commercial restrictions may conflict with deployment | High | Restrict use or obtain additional permission | Open |
| FIQH-LIC-03 | Al-Majmu contains a modern continuation with unresolved rights | High | Separate contributions and exclude uncleared content | Open |
| FIQH-DQ-01 | Repeated and missing page markers | Medium | Compare against authoritative printed editions | Open |
| FIQH-DQ-02 | Multiple authors and continuations within the same book | High | Implement passage-level authorship attribution | Open |
| FIQH-COV-01 | Balanced book counts do not guarantee comprehensive coverage | Medium | Evaluate coverage against academic paper citations | Open |
| CAT-LIC-01 | OpenITI catalog-specific rights remain unverified | High | Verify the metadata file's applicable license | Open |
| CAT-DQ-01 | Missing bibliographic fields and uncertain date interpretation | Medium | Preserve null values and verify author dates | Open |
| ACAD-LIC-01 | Abstract reuse rights remain unverified | High | Verify article-level and abstract-level permissions | Open |
| ACAD-LIC-02 | Journal licenses may not apply to historical articles | High | Verify publication-specific licensing evidence | Open |
| ACAD-REL-01 | Candidate topics may contain irrelevant articles | Medium | Perform stratified manual relevance evaluation | Open |
| ACAD-LANG-01 | Arabic language screening is heuristic | Medium | Review flagged records manually | Open |
| ACAD-DQ-01 | Missing DOIs and repeated titles | Medium | Perform bibliographic matching and verification | Open |
| EKB-ACC-01 | Direct publisher access and bulk acquisition rights remain unresolved | High | Use documented APIs and seek permission where required | Open |

All risk severity assignments are proposed
and remain subject to project review.


## 9. AI-2 Review and Approval

- Schema review: Pending.
- AI-2 approval: Pending.

## 10. Consolidated Source Decisions

| Data Category | Preferred Candidate | Format and Size | Declared License | Decision |
|---|---|---|---|---|
| Academic Abstracts | OpenAlex | JSONL, 10000 candidates, 51.17 MB | CC0 metadata; content-specific rights | Candidate corpus retained; content rights pending |
| EKB Metadata | Crossref | JSONL, 195 records, 229904 bytes | Generally reusable metadata; separate abstract rights | Supplementary metadata source |
| Quran | Tanzil Simple 1.1 | TXT, 6236 verses, 1353105 bytes | CC BY 3.0 with Tanzil conditions | Preferred text source, subject to compliance |
| Quran Metadata | Tanzil Metadata 1.0 | XML, 77234 bytes | Pending verification | Candidate metadata source |
| Hadith Collections | Open-Hadith-Data | CSV, 9 collections, 39.85 MB archive | Declared ODbL 1.0 and DbCL 1.0 | Technically suitable; upstream rights unresolved |
| Supplementary Hadith | HadeethEnc | CSV, 3582 records, 10.45 MB | Publisher-specific terms | Supplementary candidate |
| Egyptian Laws | Sukuna404 Egyptian Laws Dataset | Parquet, 479 records, 8.02 MB | Declared MIT | Candidate only; official versions and provenance pending |
| Heritage Catalog | OpenITI 2025.1.9 | TSV, 14107 version records, 12.09 MB | Corpus CC BY-NC-SA 4.0; metadata rights pending | Preferred catalog candidate |
| Fiqh Texts | OpenITI and existing local files | OpenITI mARkdown/TXT, 12 candidate books | Declared corpus license; upstream rights pending | Candidate reference collection |

### 10.1 Source Alternatives and Usage Decisions

| Data Category | Source Reference | Storage and Redistribution Decision | Alternative or Supplementary Source |
|---|---|---|---|
| Academic Papers | https://openalex.org/ | Separate bibliographic metadata from content requiring rights clearance | Crossref, EKB and DOAJ |
| Quran | https://tanzil.net/download/ | Verbatim storage and redistribution subject to published conditions | Other official Tanzil text editions |
| Quran Metadata | https://tanzil.net/docs/Quran_Metadata | Redistribution and production usage pending verification | Independently verified bibliographic metadata |
| Hadith | https://github.com/mhashim6/Open-Hadith-Data | Production use and redistribution deferred pending upstream clearance | HadeethEnc as supplementary source; fully cleared nine-book alternative still required |
| Egyptian Laws | https://huggingface.co/datasets/Sukuna404/egyptian_laws_dataset | Candidate evaluation only; production and redistribution pending | Official legal documents, Manshurat and targeted WIPO Lex verification |
| OpenITI Catalog | https://zenodo.org/records/17767721 | Metadata retained for evaluation; redistribution rights pending | Official OpenITI repository metadata |
| Fiqh Texts | https://openiti.org/ | Subject to applicable non-commercial, attribution, share-alike and upstream rights conditions | Verified editions with appropriate reuse permissions |

### 10.2 Automation Status

| Source | Script Status |
|---|---|
| OpenAlex | Implemented and executed |
| Crossref | Implemented and executed |
| Tanzil Quran | Implemented and executed |
| Tanzil Metadata | Implemented and executed |
| HadeethEnc | Implemented and executed |
| OpenITI Catalog | Implemented and executed |
| Open-Hadith-Data | Local validation executed; pinned remote download untested |
| Egyptian Laws | Local validation executed; pinned remote download untested |
| Direct EKB Bulk Acquisition | Deferred pending permission verification |

### 10.3 Deliverable Status

The source study, candidate datasets, acquisition
scripts, validation reports, and proposed schemas
have been prepared.

The initial quantitative target of 10000 candidate
Arabic abstracts has been achieved.

The following requirements remain open:

- Independent topical relevance evaluation and filter refinement following the completed 40-record AI-assisted pilot.
- Abstract-level content rights verification.
- Selection or clearance of a suitable nine-collection
  hadith dataset.
- Official provenance and currency verification
  of Egyptian legal records.
- Remaining authorized remote acquisition tests.
- OpenITI metadata and upstream text rights verification.
- AI-2 schema review and project approval.

This deliverable is ready for initial project review,
not final production adoption.

Review Date: 2026-12-24.
