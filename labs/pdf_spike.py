"""PyMuPDF (fitz) PDF extraction spike for Arabic research papers.

Extracts hierarchical text structure (Page -> Block -> Line -> Span) along with
PDF-point bounding boxes, writes UTF-8 JSON output with ``ensure_ascii=False``,
and renders annotated PNG images with red bounding boxes drawn around every
extracted text block.

Coordinate convention:
    All bounding boxes use ``[x0, y0, x1, y1]`` in PDF points (1 pt = 1/72 in),
    with the origin ``(0, 0)`` at the top-left corner of the displayed page
    (accounting for any page rotation / CropBox).

Default project layout:
    data/input/research_1.pdf        -> input PDF
    outputs/research_1.json          -> structured extraction output
    outputs/research_1/page_<N>.png  -> annotated page renders (2x scale)

Usage:
    python labs/pdf_spike.py
    python labs/pdf_spike.py --input data/input/research_1.pdf --scale 2.0
    python labs/pdf_spike.py --input data/input --output-dir outputs
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path
from typing import Any

try:
    import fitz  # PyMuPDF
except ImportError as exc:
    raise SystemExit(
        "PyMuPDF (fitz) is not installed. Install dependencies with:\n"
        "    pip install -r requirements.txt"
    ) from exc


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_INPUT = PROJECT_ROOT / "data" / "input"
DEFAULT_OUTPUT_ROOT = PROJECT_ROOT / "outputs"
DEFAULT_SCALE = 2.0

COORDINATE_CONVENTION = (
    "[x0, y0, x1, y1] in PDF points (1 pt = 1/72 in), origin (0, 0) at "
    "top-left of the displayed page"
)

# Red stroke for reliable bounding boxes; dashed orange for zero-width/unreliable ones.
BBOX_COLOR = (1.0, 0.0, 0.0)
BBOX_UNRELIABLE_COLOR = (1.0, 0.5, 0.0)
BBOX_UNRELIABLE_DASHES = "[4 2] 0"
BBOX_LINE_WIDTH = 1.0
ZERO_WIDTH_EPS = 0.1

# Keep image blocks in the structured page data; image bytes are not written to JSON.
TEXT_EXTRACTION_FLAGS = (
    fitz.TEXT_PRESERVE_LIGATURES
    | fitz.TEXT_PRESERVE_WHITESPACE
    | fitz.TEXT_DEHYPHENATE
    | fitz.TEXT_PRESERVE_IMAGES
)

# Conservative rules for systematic Word 2010 Arabic ToUnicode ligature reversals.
# Raw `text` is always preserved; these are applied only to `normalized_text`.
ARABIC_LIGATURE_RULES: list[tuple[re.Pattern[str], str]] = [
    (re.compile(r"األ"), "الأ"),
    (re.compile(r"اإل"), "الإ"),
    (re.compile(r"اآل"), "الآ"),
    (re.compile(r"(?<![\u0600-\u06FF])([وفب]?)امل(?=[\u0600-\u06FF])"), r"\1الم"),
    (re.compile(r"(?<![\u0600-\u06FF])([وفب]?)اال(?=[\u0600-\u06FF])"), r"\1الا"),
    (re.compile(r"(?<![\u0600-\u06FF])([وفب]?)احل(?=[\u0600-\u06FF])"), r"\1الح"),
    (re.compile(r"(?<![\u0600-\u06FF])([وفب]?)اخل(?=[\u0600-\u06FF])"), r"\1الخ"),
    (re.compile(r"(?<![\u0600-\u06FF])بالل(?![\u0600-\u06FF])"), "بلال"),
    (re.compile(r"(?<![\u0600-\u06FF])([وفب]?)هللا(?![\u0600-\u06FF])"), r"\1الله"),
    (re.compile(r"(?<![\u0600-\u06FF])([و]?)ال(?![\u0600-\u06FF])"), r"\1لا"),
    (re.compile(r"(?<![\u0600-\u06FF])يف(?![\u0600-\u06FF])"), "في"),
    (re.compile(r"(?<![\u0600-\u06FF])اليت(?![\u0600-\u06FF])"), "التي"),
]


def round_bbox(bbox: tuple[float, ...] | list[float], digits: int = 2) -> list[float]:
    """Round a 4-element bounding box ``[x0, y0, x1, y1]`` to PDF points."""
    return [round(float(coord), digits) for coord in bbox]


def union_bboxes(bboxes: list[list[float]]) -> list[float]:
    """Return the enclosing bounding box for a non-empty list of bboxes."""
    return round_bbox([
        min(b[0] for b in bboxes),
        min(b[1] for b in bboxes),
        max(b[2] for b in bboxes),
        max(b[3] for b in bboxes),
    ])


def is_zero_width_span(text: str, bbox: list[float]) -> bool:
    """Return True if a non-diacritic span reports ~0 horizontal advance width."""
    stripped = text.strip()
    if not stripped:
        return False
    # Standalone Arabic combining marks naturally have zero advance width.
    if all(unicodedata.category(ch) == "Mn" for ch in stripped):
        return False
    return (bbox[2] - bbox[0]) < ZERO_WIDTH_EPS


def normalize_arabic_text(text: str) -> str:
    """Fix known Arabic ToUnicode ligature reversals without altering raw text."""
    normalized = text
    for pattern, replacement in ARABIC_LIGATURE_RULES:
        normalized = pattern.sub(replacement, normalized)
    return normalized


def open_pdf(pdf_path: Path) -> fitz.Document:
    """Open and validate a PDF file using PyMuPDF.

    Raises:
        FileNotFoundError: If ``pdf_path`` does not exist.
        ValueError: If the path is not a file, cannot be opened as a PDF, or is
            encrypted without an empty password.
    """
    if not pdf_path.exists():
        raise FileNotFoundError(
            f"PDF file not found: {pdf_path}\n"
            "Place the PDF in data/input/research_1.pdf (or pass --input <path>)."
        )
    if not pdf_path.is_file():
        raise ValueError(f"Expected a PDF file path, but got: {pdf_path}")

    try:
        doc = fitz.open(pdf_path)
    except Exception as exc:
        raise ValueError(f"Failed to open PDF '{pdf_path}': {exc}") from exc

    if doc.is_encrypted and not doc.authenticate(""):
        doc.close()
        raise ValueError(
            f"PDF '{pdf_path}' is password-protected and cannot be read without a password."
        )

    if doc.page_count == 0:
        doc.close()
        raise ValueError(f"PDF '{pdf_path}' contains 0 pages.")

    return doc


def extract_span_data(span: dict[str, Any]) -> dict[str, Any] | None:
    """Extract structured data for a non-whitespace text span."""
    text = span.get("text", "")
    if not text.strip():
        return None
    bbox = round_bbox(span["bbox"])
    return {
        "text": text,
        "bbox": bbox,
        "bbox_reliable": not is_zero_width_span(text, bbox),
        "font": span.get("font", ""),
        "size": round(float(span.get("size", 0.0)), 2),
    }


def extract_line_data(line: dict[str, Any]) -> dict[str, Any] | None:
    """Extract structured data for a non-empty text line and its non-space spans.

    Whitespace-only spans are excluded so they do not bloat bounding boxes or
    produce empty annotations, while internal spacing between words is preserved
    in the joined line ``text``.
    """
    spans: list[dict[str, Any]] = []
    text_parts: list[str] = []
    pending_space = False

    for raw_span in line.get("spans", []):
        extracted = extract_span_data(raw_span)
        if extracted is None:
            if spans:
                pending_space = True
            continue
        if (
            pending_space
            and text_parts
            and not text_parts[-1][-1].isspace()
            and not extracted["text"][0].isspace()
        ):
            text_parts.append(" ")
        text_parts.append(extracted["text"])
        spans.append(extracted)
        pending_space = False

    if not spans:
        return None

    line_text = "".join(text_parts)
    if not line_text.strip():
        return None

    return {
        "bbox": union_bboxes([span["bbox"] for span in spans]),
        "bbox_reliable": all(span["bbox_reliable"] for span in spans),
        "text": line_text,
        "spans": spans,
    }


def extract_text_block(block: dict[str, Any], block_id: int) -> dict[str, Any] | None:
    """Extract structured data for a non-empty text block (type == 0).

    Returns ``None`` for non-text blocks (e.g., images) and whitespace-only
    blocks so callers never mix image blocks or blank spacers into text blocks.
    """
    if block.get("type") != 0:
        return None

    lines: list[dict[str, Any]] = []
    for raw_line in block.get("lines", []):
        extracted = extract_line_data(raw_line)
        if extracted is not None:
            lines.append(extracted)

    if not lines:
        return None

    block_text = "\n".join(line["text"] for line in lines)
    if not block_text.strip():
        return None

    return {
        "block_id": block_id,
        "type": "text",
        "bbox": union_bboxes([line["bbox"] for line in lines]),
        "bbox_reliable": all(line["bbox_reliable"] for line in lines),
        "text": block_text,
        "normalized_text": normalize_arabic_text(block_text),
        "lines": lines,
    }


def extract_page_data(page: fitz.Page, page_number: int) -> dict[str, Any]:
    """Extract dimensions and hierarchical text blocks from a single page."""
    rect = page.rect
    raw_dict = page.get_text("dict", flags=TEXT_EXTRACTION_FLAGS)

    blocks: list[dict[str, Any]] = []
    image_blocks: list[dict[str, Any]] = []
    empty_text_blocks = 0
    for raw_block in raw_dict.get("blocks", []):
        if raw_block.get("type") == 1:
            image_blocks.append({
                "type": "image",
                "bbox": round_bbox(raw_block["bbox"]),
            })
            continue
        extracted = extract_text_block(raw_block, block_id=len(blocks))
        if extracted is not None:
            blocks.append(extracted)
        else:
            empty_text_blocks += 1

    return {
        "page_number": page_number,
        "width": round(float(rect.width), 2),
        "height": round(float(rect.height), 2),
        "rotation": int(page.rotation),
        "blocks": blocks,
        "image_blocks": image_blocks,
        "empty_text_block_count": empty_text_blocks,
    }


def extract_document_data(doc: fitz.Document, file_name: str) -> dict[str, Any]:
    """Extract hierarchical text data for every page in ``doc``."""
    pages = [
        extract_page_data(doc[page_index], page_number=page_index + 1)
        for page_index in range(doc.page_count)
    ]
    return {
        "file_name": file_name,
        "page_count": doc.page_count,
        "coordinate_convention": COORDINATE_CONVENTION,
        "pages": pages,
    }


def save_json(data: dict[str, Any], output_path: Path) -> None:
    """Write extraction data to a UTF-8 JSON file preserving Arabic text."""
    try:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        with output_path.open("w", encoding="utf-8") as handle:
            json.dump(data, handle, ensure_ascii=False, indent=2)
    except OSError as exc:
        raise OSError(f"Failed to write JSON output to '{output_path}': {exc}") from exc


def render_annotated_page(
    doc: fitz.Document,
    page_index: int,
    blocks: list[dict[str, Any]],
    output_path: Path,
    scale: float = DEFAULT_SCALE,
) -> None:
    """Render a page to PNG with red rectangles around each text block.

    Drawing is performed on an isolated one-page in-memory copy so the source
    PDF document is never mutated. When a page is rotated, bboxes from
    ``get_text("dict")`` (display coordinates) are transformed back via
    ``derotation_matrix`` so vector rectangles align precisely with the text.
    """
    if scale <= 0:
        raise ValueError(f"Rendering scale must be positive, got {scale}.")

    output_path.parent.mkdir(parents=True, exist_ok=True)

    temp_doc = fitz.open()
    try:
        temp_doc.insert_pdf(doc, from_page=page_index, to_page=page_index)
        temp_page = temp_doc[0]

        if blocks:
            derotate = temp_page.derotation_matrix
            reliable_shape = temp_page.new_shape()
            unreliable_shape = temp_page.new_shape()
            has_reliable = False
            has_unreliable = False
            for block in blocks:
                rect = fitz.Rect(block["bbox"]) * derotate
                if block.get("bbox_reliable", True):
                    reliable_shape.draw_rect(rect)
                    has_reliable = True
                else:
                    unreliable_shape.draw_rect(rect)
                    has_unreliable = True
            if has_reliable:
                reliable_shape.finish(color=BBOX_COLOR, width=BBOX_LINE_WIDTH)
                reliable_shape.commit(overlay=True)
            if has_unreliable:
                unreliable_shape.finish(
                    color=BBOX_UNRELIABLE_COLOR,
                    width=BBOX_LINE_WIDTH,
                    dashes=BBOX_UNRELIABLE_DASHES,
                )
                unreliable_shape.commit(overlay=True)

        matrix = fitz.Matrix(scale, scale)
        pixmap = temp_page.get_pixmap(matrix=matrix, alpha=False)
        pixmap.save(str(output_path))
    except OSError as exc:
        raise OSError(f"Failed to save annotated PNG to '{output_path}': {exc}") from exc
    finally:
        temp_doc.close()


def collect_diagnostics(data: dict[str, Any]) -> dict[str, Any]:
    """Compute automatic structural and Arabic Unicode quality metrics."""
    total_blocks = 0
    total_lines = 0
    total_spans = 0
    empty_pages: list[int] = []
    image_only_pages: list[int] = []
    total_image_blocks = 0
    out_of_bounds_blocks = 0
    invalid_bboxes = 0
    unreliable_blocks = 0
    unreliable_spans = 0
    normalized_changed_blocks = 0

    arabic_base_chars = 0       # U+0600..U+06FF
    arabic_pres_a_chars = 0     # U+FB50..U+FDFF
    arabic_pres_b_chars = 0     # U+FE70..U+FEFF
    replacement_chars = 0       # U+FFFD
    pua_chars = 0               # U+E000..U+F8FF
    fonts: dict[str, int] = {}

    for page in data["pages"]:
        blocks = page["blocks"]
        image_blocks = page.get("image_blocks", [])
        total_image_blocks += len(image_blocks)
        if not blocks or all(not b["text"].strip() for b in blocks):
            empty_pages.append(page["page_number"])
            if image_blocks:
                image_only_pages.append(page["page_number"])

        pw, ph = page["width"], page["height"]
        for block in blocks:
            total_blocks += 1
            x0, y0, x1, y1 = block["bbox"]
            if x1 < x0 or y1 < y0:
                invalid_bboxes += 1
            if x0 < -1 or y0 < -1 or x1 > pw + 1 or y1 > ph + 1:
                out_of_bounds_blocks += 1
            if not block.get("bbox_reliable", True):
                unreliable_blocks += 1
            if block.get("normalized_text", block["text"]) != block["text"]:
                normalized_changed_blocks += 1

            for line in block["lines"]:
                total_lines += 1
                for span in line["spans"]:
                    total_spans += 1
                    if not span.get("bbox_reliable", True):
                        unreliable_spans += 1
                    font_name = span.get("font", "")
                    fonts[font_name] = fonts.get(font_name, 0) + 1
                    for ch in span.get("text", ""):
                        cp = ord(ch)
                        if 0x0600 <= cp <= 0x06FF:
                            arabic_base_chars += 1
                        elif 0xFB50 <= cp <= 0xFDFF:
                            arabic_pres_a_chars += 1
                        elif 0xFE70 <= cp <= 0xFEFF:
                            arabic_pres_b_chars += 1
                        elif cp == 0xFFFD:
                            replacement_chars += 1
                        elif 0xE000 <= cp <= 0xF8FF:
                            pua_chars += 1

    top_fonts = sorted(fonts.items(), key=lambda item: item[1], reverse=True)[:15]
    return {
        "page_count": data["page_count"],
        "total_blocks": total_blocks,
        "total_lines": total_lines,
        "total_spans": total_spans,
        "empty_pages": empty_pages,
        "image_only_pages": image_only_pages,
        "total_image_blocks": total_image_blocks,
        "invalid_bboxes": invalid_bboxes,
        "out_of_bounds_blocks": out_of_bounds_blocks,
        "unreliable_blocks": unreliable_blocks,
        "unreliable_spans": unreliable_spans,
        "normalized_changed_blocks": normalized_changed_blocks,
        "arabic_base_chars": arabic_base_chars,
        "arabic_presentation_forms_a": arabic_pres_a_chars,
        "arabic_presentation_forms_b": arabic_pres_b_chars,
        "replacement_chars_ufffd": replacement_chars,
        "private_use_area_chars": pua_chars,
        "unique_fonts": len(fonts),
        "top_fonts": top_fonts,
    }


def process_pdf(
    pdf_path: Path,
    output_root: Path,
    scale: float = DEFAULT_SCALE,
) -> dict[str, Any]:
    """Run extraction, JSON export, and annotated PNG rendering for one PDF."""
    stem = pdf_path.stem
    json_path = output_root / f"{stem}.json"
    images_dir = output_root / stem

    doc = open_pdf(pdf_path)
    try:
        data = extract_document_data(doc, file_name=pdf_path.name)
        save_json(data, json_path)

        images_dir.mkdir(parents=True, exist_ok=True)
        for page_index, page_data in enumerate(data["pages"]):
            png_path = images_dir / f"page_{page_data['page_number']}.png"
            render_annotated_page(
                doc=doc,
                page_index=page_index,
                blocks=page_data["blocks"],
                output_path=png_path,
                scale=scale,
            )
    finally:
        doc.close()

    diagnostics = collect_diagnostics(data)
    return {
        "pdf_path": str(pdf_path),
        "json_path": str(json_path),
        "images_dir": str(images_dir),
        "diagnostics": diagnostics,
    }


def resolve_input_pdfs(input_path: Path) -> list[Path]:
    """Return a list of PDF paths from either a single file or a directory."""
    if not input_path.exists():
        raise FileNotFoundError(
            f"Input path does not exist: {input_path}\n"
            "Place research_1.pdf in data/input/ or pass --input <file-or-dir>."
        )
    if input_path.is_file():
        return [input_path]
    if input_path.is_dir():
        pdfs = sorted(
            (path for path in input_path.iterdir() if path.is_file() and path.suffix.lower() == ".pdf"),
            key=lambda path: path.name.casefold(),
        )
        if not pdfs:
            raise FileNotFoundError(f"No PDF files found in directory: {input_path}")
        return pdfs
    raise ValueError(f"Unsupported input path: {input_path}")


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    """Parse CLI arguments."""
    parser = argparse.ArgumentParser(
        description="Extract Arabic PDF text hierarchy and bounding boxes with PyMuPDF."
    )
    parser.add_argument(
        "--input",
        type=Path,
        default=DEFAULT_INPUT,
        help="Path to a PDF file or a directory of PDFs (default: data/input).",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=DEFAULT_OUTPUT_ROOT,
        help="Root output directory for JSON files and PNG folders (default: outputs).",
    )
    parser.add_argument(
        "--scale",
        type=float,
        default=DEFAULT_SCALE,
        help="Rendering scale factor for annotated PNG pages (default: 2.0).",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    """CLI entry point."""
    args = parse_args(argv)

    try:
        pdf_paths = resolve_input_pdfs(args.input)
    except (FileNotFoundError, ValueError, OSError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    successful_pdfs = 0
    processed_pages = 0
    total_errors = 0
    total_warnings = 0

    print(f"Discovered {len(pdf_paths)} PDF file(s) in: {args.input}")
    for pdf_path in pdf_paths:
        print(f"\nProcessing PDF: {pdf_path.name}")
        try:
            result = process_pdf(pdf_path, args.output_dir, scale=args.scale)
            diag = result["diagnostics"]
            successful_pdfs += 1
            processed_pages += diag["page_count"]

            warning_count = (
                len(diag["empty_pages"])
                + diag["invalid_bboxes"]
                + diag["out_of_bounds_blocks"]
                + diag["unreliable_blocks"]
                + diag["unreliable_spans"]
                + diag["replacement_chars_ufffd"]
                + diag["private_use_area_chars"]
            )
            total_warnings += warning_count

            print(f"  Filename                 : {pdf_path.name}")
            print(f"  Number of pages          : {diag['page_count']}")
            print(f"  Pages processed successfully: {diag['page_count']}/{diag['page_count']}")
            print(f"  Extracted text blocks    : {diag['total_blocks']}")
            print(f"  Image blocks             : {diag['total_image_blocks']}")
            print(f"  Errors                   : 0")
            print(f"  Warnings                 : {warning_count}")
            print(f"  JSON saved               : {result['json_path']}")
            print(f"  PNGs saved               : {result['images_dir']}")
            print(
                f"  Structure                : {diag['total_lines']} lines, "
                f"{diag['total_spans']} spans"
            )
            print(
                f"  Arabic                   : base={diag['arabic_base_chars']}, "
                f"presA={diag['arabic_presentation_forms_a']}, "
                f"presB={diag['arabic_presentation_forms_b']}, "
                f"U+FFFD={diag['replacement_chars_ufffd']}, "
                f"PUA={diag['private_use_area_chars']}"
            )
            if diag["empty_pages"]:
                print(f"  Empty pages              : {diag['empty_pages']}")
            if diag["image_only_pages"]:
                print(f"  Image-only pages         : {diag['image_only_pages']}")
            if diag["invalid_bboxes"] or diag["out_of_bounds_blocks"]:
                print(
                    f"  BBox flags               : invalid={diag['invalid_bboxes']}, "
                    f"out_of_bounds={diag['out_of_bounds_blocks']}"
                )
            if diag["unreliable_blocks"] or diag["unreliable_spans"]:
                print(
                    f"  Unreliable               : {diag['unreliable_blocks']} blocks, "
                    f"{diag['unreliable_spans']} spans"
                )
        except Exception as exc:
            total_errors += 1
            print(f"  Filename                 : {pdf_path.name}")
            print(f"  Number of pages          : unavailable")
            print(f"  Pages processed successfully: 0")
            print(f"  Extracted text blocks    : 0")
            print(f"  Errors                   : 1")
            print(f"  Warnings                 : 0")
            print(f"  ERROR                    : {exc}", file=sys.stderr)

    print("\nBatch summary")
    print(f"  PDFs discovered          : {len(pdf_paths)}")
    print(f"  PDFs processed successfully: {successful_pdfs}")
    print(f"  Total pages processed    : {processed_pages}")
    print(f"  Total errors             : {total_errors}")
    print(f"  Total warnings           : {total_warnings}")
    if total_errors:
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

