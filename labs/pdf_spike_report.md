# AI-01: Arabic PDF Blocks Spike — Acceptance Report

## Scope and method

- Inputs: all five PDFs discovered under `data/input/`.
- Extractor: PyMuPDF structured dictionary extraction with image preservation enabled.
- Results: 5/5 PDFs and 323/323 pages processed; 0 processing errors.
- Render scale: 2.0x. Every page has an overlay PNG.
- JSON text values preserve extracted raw text; `normalized_text` is heuristic and must not be treated as source-corrected text.
- Automated checks below cover JSON structure, character counts, image-block presence, and bounding-box ranges. They do not establish semantic correctness or reading order.
- Visual inspection was sampled, not exhaustive: research 1 pages 1, 2, 3, 7, 19, 27, 60; research 2 pages 1 and 10; research 3 pages 1 and 10; research 4 pages 1 and 2; research 5 pages 1 and 2.

## Batch inventory and automated checks

| PDF | Pages | Text blocks | Lines | Spans | Image blocks | Empty text blocks | Arabic base chars | U+FFFD | PUA | JSON |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `research_1.pdf` | 60 | 1,244 | 2,908 | 3,329 | 773 | 650 | 60,959 | 0 | 87 | `outputs/research_1.json` |
| `research_2.pdf` | 69 | 1,601 | 3,749 | 4,106 | 299 | 294 | 71,924 | 0 | 0 | `outputs/research_2.json` |
| `research_3.pdf` | 69 | 1,601 | 3,749 | 4,106 | 299 | 294 | 71,924 | 0 | 0 | `outputs/research_3.json` |
| `research_4.pdf` | 35 | 645 | 1,699 | 1,817 | 136 | 186 | 36,718 | 0 | 0 | `outputs/research_4.json` |
| `research_5.pdf` | 90 | 1,598 | 4,544 | 5,192 | 356 | 557 | 131,311 | 0 | 0 | `outputs/research_5.json` |

All five JSON files parsed. JSON page counts matched the PDFs, and all 323 expected sequential PNG filenames were present. No invalid or out-of-page text/image bounding boxes were found by the automated range check. `U+FFFD` was absent; this is not proof that every Arabic character is correct. PUA characters were present in research 1.

The output root contains only the five JSON files, five matching PNG folders, and this report. No PDFs or temporary files are in `outputs/`.

## Per-paper evaluation

### research_1.pdf

**A. Arabic text quality**
- Automated: 60,959 Arabic-base characters, 0 replacement characters, and 87 PUA characters.
- Visual/raw-text evidence: ligature and character-order transpositions, mixed digit forms, punctuation displacement, and mixed Arabic-English ordering issues were observed in the prior detailed review. Page 3 includes a split email in extracted text. Thus the extracted Arabic is not consistently correct even though it is often readable.
- Character connectivity and every word were not exhaustively checked.

**B. Reading order**
- Sampled pages 7, 19, 27, and 60 show generally readable top-to-bottom body flow. RTL/LTR punctuation and email ordering can be wrong; running headers also appear fragmented.
- Multi-column behavior was not validated; sampled pages do not establish how all pages or columns behave.

**C. Bounding-box accuracy**
- Sampled body-text boxes are generally close to visible lines. Page 3 has a title/font-metric failure: the main title is largely unboxed and a narrow/zero-width mark appears beside it. Some header and decorative boxes are also noisy.
- Automated range checks pass but do not measure how tightly boxes fit glyphs.

**D. Layout handling**
- Titles/authors: cover page 1 boxes align; page 3 title bbox failure noted.
- Paragraphs/headings: sampled body lines are mostly individually boxed, but paragraph grouping and heading boundaries are inconsistent.
- Tables: not verified; no table-specific visual sample.
- Footnotes/references: only limited sampled-page review; not confirmed throughout the paper.
- OCR: no sampled region established a need for OCR on digital text. Scanned/image-only status of all pages was not exhaustively reviewed.

### research_2.pdf

**A. Arabic text quality**
- Automated: 71,924 Arabic-base characters, 0 replacement characters, and 0 PUA characters.
- The inspected cover and page 10 render as readable Arabic. Raw text contains visible ligature/order artifacts in sampled text (for example, `األزه`/`باملنوفية` forms where the image shows conventional joined spellings); normalization changes some of these but is heuristic.
- No exhaustive check for missing or disconnected characters was performed.

**B. Reading order**
- The sampled cover and page 10 are visually arranged RTL; page 10's outline descends in a usable sequence. Automated extraction alone does not verify the logical order of all blocks.
- Multi-column behavior was not validated.

**C. Bounding-box accuracy**
- Page 1 title/author and page 10 headings/list lines have rectangles that generally track the visible text. Some content is split across separate boxes.
- This is a sample-only visual assessment; automated bbox bounds do not confirm glyph-level tightness.

**D. Layout handling**
- Titles/authors and headings: visually inspected on page 1 and page 10; boxes generally align.
- Paragraphs: page 10 shows fragmented line/heading blocks.
- Tables, footnotes, and references: not visually verified.
- OCR: no scanned-only page was identified in the inspected samples; no conclusion for all pages.

### research_3.pdf

**A. Arabic text quality**
- Automated: 71,924 Arabic-base characters, 0 replacement characters, and 0 PUA characters.
- The inspected cover and page 10 show readable Arabic. Sampled raw text has ligature/order artifacts similar to research 2; absence of replacement characters does not imply character-perfect extraction.
- No exhaustive check for missing or disconnected characters was performed.

**B. Reading order**
- Sampled pages 1 and 10 are visually RTL and the page 10 outline is arranged top-to-bottom in a usable sequence. Full document reading order was not established.
- Multi-column behavior was not validated.

**C. Bounding-box accuracy**
- Sampled title/author and page 10 outline boxes generally align to visible text. Some headings/lines are segmented into separate boxes.
- Remaining pages were not visually checked for alignment.

**D. Layout handling**
- Titles/authors and headings: visually inspected on pages 1 and 10; sampled boxes generally align.
- Paragraphs: page 10 has line-level/fragmented segmentation.
- Tables, footnotes, and references: not visually verified.
- OCR: no scanned-only page was identified in the inspected samples; no conclusion for all pages. Its automated counts match research 2, but that alone does not establish identical source content.

### research_4.pdf

**A. Arabic text quality**
- Automated: 36,718 Arabic-base characters, 0 replacement characters, and 0 PUA characters.
- The page 2 title/author sample is visually readable. Character-level correctness and connectivity across the remaining pages were not exhaustively checked.

**B. Reading order**
- Page 2's sampled title and author content is laid out RTL. Whole-document block order is not manually verified.
- Multi-column behavior was not validated.

**C. Bounding-box accuracy**
- Page 2 title/author boxes visually track the text. Page 1 has no extracted text or image blocks and its overlay is blank.
- Other pages were not visually checked for bbox alignment.

**D. Layout handling**
- Titles/authors: page 2 visually sampled and boxes appear aligned.
- Paragraphs: not sampled.
- Tables, footnotes, and references: not visually verified.
- OCR: page 1 produced no text or image blocks and appears blank in its overlay; this does not establish that it is a scanned page. Inspect the source page manually before deciding whether OCR is appropriate.

### research_5.pdf

**A. Arabic text quality**
- Automated: 131,311 Arabic-base characters, 0 replacement characters, and 0 PUA characters.
- The page 2 title/author sample is visually readable. Character-level correctness and connectivity across the remaining pages were not exhaustively checked.

**B. Reading order**
- Page 2's sampled title and author content is laid out RTL. Whole-document block order is not manually verified.
- Multi-column behavior was not validated.

**C. Bounding-box accuracy**
- Page 2 title/author boxes visually track the text. Page 1 has no extracted text or image blocks and its overlay is blank.
- Other pages were not visually checked for bbox alignment.

**D. Layout handling**
- Titles/authors: page 2 visually sampled and boxes appear aligned.
- Paragraphs: not sampled.
- Tables, footnotes, and references: not visually verified.
- OCR: page 1 produced no text or image blocks and appears blank in its overlay; this does not establish that it is a scanned page. Inspect the source page manually before deciding whether OCR is appropriate.

## Streamlit compatibility and deliverable paths

The existing viewer discovers JSON files directly in `outputs/` and consumes page dimensions, `page_number`, `blocks`, `bbox`, `text`, `normalized_text`, `lines`, and `spans`. Those fields remain present. `block_id`, `image_blocks`, and `empty_text_block_count` are additive. The JSON files remain in the expected root location, and page images remain in `outputs/<stem>/page_<number>.png`.

The report is provided at both `outputs/pdf_spike_report.md` and `labs/pdf_spike_report.md`. The original output report is retained.
