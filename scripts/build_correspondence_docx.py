#!/usr/bin/env python3
"""Zero-dependency OOXML (.docx) generator for academic correspondence.

Builds Microsoft-Word-clean .docx files directly from structured JSON (or
Markdown-frontmatter / fenced-JSON specs) using ONLY Python 3.10+ standard
library modules.

Supported document modes:
  1. initial_cover_letter   -- Initial submission cover letter (1-page spec)
  2. revision_cover_letter  -- Revision / resubmission / transfer cover letter
  3. response_to_reviewers  -- Point-by-point response to reviewers with
                               color-coded replies, indented italic quotes,
                               native 1.0 pt / 0.75 pt three-line tables,
                               and aspect-ratio-locked inline PNG/JPG images.

Guarantees:
  - 100% Times New Roman across all 4 OOXML font slots (ascii, hAnsi, cs, eastAsia)
  - Tracking OFF (<w:trackRevisions> absent), 0 revisions, 0 comments
  - 0 highlights (<w:highlight> absent), 0 paragraph/cell shading fills
  - 0 blank spacer paragraphs (real pt before/after spacing and pageBreakBefore)
  - Valid OOXML ZIP parts that open cleanly in Microsoft Word without repairs
"""

from __future__ import annotations

import argparse
import datetime as _dt
import json
from pathlib import Path
import re
import struct
import sys
from typing import Any
import xml.etree.ElementTree as ET
from xml.sax.saxutils import escape as xml_escape
import zipfile

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

# ---------------------------------------------------------------------------
# Constants & Unit Conversions
# ---------------------------------------------------------------------------

FONT_NAME = "Times New Roman"
BLACK_HEX = "000000"
BLUE_THEMES: dict[str, str] = {
    "modern": "002FFE",
    "classic": "0070C0",
}

# Paper profiles: (width_dxa, height_dxa, default_margins_pt(top, bottom, left, right))
PAPER_PROFILES: dict[str, tuple[int, int, tuple[float, float, float, float]]] = {
    "a4": (11906, 16838, (72.0, 72.0, 90.0, 90.0)),
    "letter": (12240, 15840, (72.0, 72.0, 90.0, 90.0)),
    "letter_compact": (12240, 15840, (65.2, 65.2, 90.0, 90.0)),
}

EMU_PER_CM = 360000
EMU_PER_PT = 12700
TWIPS_PER_PT = 20

W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
R_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
WP_NS = "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
A_NS = "http://schemas.openxmlformats.org/drawingml/2006/main"
PIC_NS = "http://schemas.openxmlformats.org/drawingml/2006/picture"

VALID_MODES = (
    "initial_cover_letter",
    "revision_cover_letter",
    "response_to_reviewers",
)


def normalize_mode(raw: str) -> str:
    cleaned = raw.strip().lower().replace("-", "_").replace(" ", "_")
    aliases = {
        "initial": "initial_cover_letter",
        "initial_cl": "initial_cover_letter",
        "initial_cover_letter": "initial_cover_letter",
        "revision": "revision_cover_letter",
        "revision_cl": "revision_cover_letter",
        "revision_cover_letter": "revision_cover_letter",
        "response": "response_to_reviewers",
        "rebuttal": "response_to_reviewers",
        "response_to_reviewers": "response_to_reviewers",
    }
    if cleaned not in aliases:
        raise ValueError(
            f"Unsupported mode '{raw}'. Choose from: {', '.join(VALID_MODES)}"
        )
    return aliases[cleaned]


def pt_to_twips(pt: float) -> int:
    return int(round(pt * TWIPS_PER_PT))


def pt_to_half_pt(pt: float) -> int:
    return int(round(pt * 2.0))


def line_mult_to_240(mult: float) -> int:
    return int(round(mult * 240.0))


def attr_escape(value: str) -> str:
    return xml_escape(value, {'"': "&quot;", "'": "&apos;"})


# ---------------------------------------------------------------------------
# Pure-Stdlib Image Dimension Reader (PNG & JPEG)
# ---------------------------------------------------------------------------

def read_image_dimensions_bytes(data: bytes, label: str = "<bytes>") -> tuple[int, int, str]:
    """Return (width_px, height_px, ext) for PNG or JPEG bytes using stdlib struct."""
    if len(data) < 24:
        raise ValueError(f"Image data too small or corrupted: {label}")

    # PNG: 8-byte signature + length(4) + 'IHDR'(4) + width(4) + height(4)
    if data[:8] == b"\x89PNG\r\n\x1a\n":
        chunk_type = data[12:16]
        if chunk_type != b"IHDR":
            raise ValueError(f"Invalid PNG header (missing IHDR): {label}")
        width, height = struct.unpack(">II", data[16:24])
        if width <= 0 or height <= 0:
            raise ValueError(f"Invalid PNG dimensions ({width}x{height}): {label}")
        return int(width), int(height), "png"

    # JPEG: SOI 0xFFD8 followed by marker segments up to SOF0..SOF15
    if data[:2] == b"\xff\xd8":
        pos = 2
        n = len(data)
        sof_markers = {
            0xC0, 0xC1, 0xC2, 0xC3,
            0xC5, 0xC6, 0xC7,
            0xC9, 0xCA, 0xCB,
            0xCD, 0xCE, 0xCF,
        }
        while pos < n:
            while pos < n and data[pos] != 0xFF:
                pos += 1
            while pos < n and data[pos] == 0xFF:
                pos += 1
            if pos >= n:
                break
            marker = data[pos]
            pos += 1
            if marker in (0xD8, 0xD9, 0x01) or (0xD0 <= marker <= 0xD7):
                continue
            if pos + 2 > n:
                break
            seg_len = struct.unpack(">H", data[pos : pos + 2])[0]
            if seg_len < 2 or pos + seg_len > n:
                break
            if marker in sof_markers:
                if pos + 7 > n:
                    break
                height, width = struct.unpack(">HH", data[pos + 3 : pos + 7])
                if width <= 0 or height <= 0:
                    raise ValueError(
                        f"Invalid JPEG dimensions ({width}x{height}): {label}"
                    )
                return int(width), int(height), "jpg"
            pos += seg_len
        raise ValueError(f"Could not locate SOF dimensions in JPEG: {label}")

    raise ValueError(
        f"Unsupported image format for {label}. Only PNG and JPEG are supported."
    )


def read_image_dimensions(image_path: Path) -> tuple[int, int, str]:
    """Return (width_px, height_px, ext) for PNG or JPEG using stdlib struct."""
    return read_image_dimensions_bytes(image_path.read_bytes(), str(image_path))


# ---------------------------------------------------------------------------
# Inline Markdown Span Parser (**bold**, *italic*, ***bold-italic***, ^{sup}, _{sub})
# ---------------------------------------------------------------------------

_INLINE_TOKEN_RE = re.compile(
    r"(\*\*\*[^*\n]+?\*\*\*|\*\*[^*\n]+?\*\*|\*(?!\s)[^*\n]+?(?<!\s)\*|\^\{[^{}\n]+?\}|_\{[^{}\n]+?\})"
)


def parse_inline_spans(
    text: str,
    base_bold: bool = False,
    base_italic: bool = False,
    base_color: str = BLACK_HEX,
    base_size_pt: float = 11.0,
) -> list[dict[str, Any]]:
    """Split lightweight inline **bold**, *italic*, ^{sup}, and _{sub} spans into runs.

    Bare underscores without braces remain literal so accidental code variables
    are preserved and caught by the auditor.
    """
    if not text:
        return []
    runs: list[dict[str, Any]] = []
    pos = 0
    for m in _INLINE_TOKEN_RE.finditer(text):
        if m.start() > pos:
            runs.append(
                {
                    "text": text[pos : m.start()],
                    "bold": base_bold,
                    "italic": base_italic,
                    "color": base_color,
                    "size_pt": base_size_pt,
                }
            )
        tok = m.group(0)
        b, it, va = base_bold, base_italic, None
        if tok.startswith("***") and tok.endswith("***"):
            inner = tok[3:-3]
            b, it = True, True
        elif tok.startswith("**") and tok.endswith("**"):
            inner = tok[2:-2]
            b = True
        elif tok.startswith("^{") and tok.endswith("}"):
            inner = tok[2:-1]
            va = "superscript"
        elif tok.startswith("_{") and tok.endswith("}"):
            inner = tok[2:-1]
            va = "subscript"
        else:
            inner = tok[1:-1]
            it = True
        if inner:
            runs.append(
                {
                    "text": inner,
                    "bold": b,
                    "italic": it,
                    "color": base_color,
                    "size_pt": base_size_pt,
                    "vert_align": va,
                }
            )
        pos = m.end()
    if pos < len(text):
        runs.append(
            {
                "text": text[pos:],
                "bold": base_bold,
                "italic": base_italic,
                "color": base_color,
                "size_pt": base_size_pt,
            }
        )
    return runs


# ---------------------------------------------------------------------------
# OOXML Fragment Builders (Strict Schema Element Ordering)
# ---------------------------------------------------------------------------

def build_rpr_xml(
    size_pt: float,
    color: str = BLACK_HEX,
    bold: bool = False,
    italic: bool = False,
    vert_align: str | None = None,
) -> str:
    sz = pt_to_half_pt(size_pt)
    color_clean = color.lstrip("#").upper()
    parts = [
        "<w:rPr>",
        (
            f'<w:rFonts w:ascii="{FONT_NAME}" w:hAnsi="{FONT_NAME}" '
            f'w:eastAsia="{FONT_NAME}" w:cs="{FONT_NAME}"/>'
        ),
    ]
    if bold:
        parts.append("<w:b/><w:bCs/>")
    if italic:
        parts.append("<w:i/><w:iCs/>")
    parts.append(f'<w:color w:val="{attr_escape(color_clean)}"/>')
    parts.append(f'<w:sz w:val="{sz}"/><w:szCs w:val="{sz}"/>')
    if vert_align in ("superscript", "subscript"):
        parts.append(f'<w:vertAlign w:val="{vert_align}"/>')
    parts.append("</w:rPr>")
    return "".join(parts)


def build_run_xml(
    text: str,
    size_pt: float,
    color: str = BLACK_HEX,
    bold: bool = False,
    italic: bool = False,
    vert_align: str | None = None,
) -> str:
    rpr = build_rpr_xml(
        size_pt=size_pt,
        color=color,
        bold=bold,
        italic=italic,
        vert_align=vert_align,
    )
    lines = text.split("\n")
    content_parts: list[str] = []
    for idx, line in enumerate(lines):
        if idx > 0:
            content_parts.append("<w:br/>")
        if line:
            content_parts.append(
                f'<w:t xml:space="preserve">{xml_escape(line)}</w:t>'
            )
    if not content_parts:
        content_parts.append('<w:t xml:space="preserve"></w:t>')
    return f"<w:r>{rpr}{''.join(content_parts)}</w:r>"


def build_paragraph_xml(
    runs: list[dict[str, Any]],
    jc: str = "both",
    before_pt: float = 0.0,
    after_pt: float = 0.0,
    line_mult: float = 1.15,
    left_pt: float = 0.0,
    right_pt: float = 0.0,
    first_line_pt: float = 0.0,
    hanging_pt: float = 0.0,
    keep_next: bool = False,
    keep_lines: bool = False,
    page_break_before: bool = False,
    default_size_pt: float = 11.0,
    default_color: str = BLACK_HEX,
) -> str:
    """Build a schema-valid <w:p> with strict OOXML <w:pPr> child order."""
    ppr_parts = ["<w:pPr>", '<w:pStyle w:val="Normal"/>']
    if keep_next:
        ppr_parts.append("<w:keepNext/>")
    if keep_lines:
        ppr_parts.append("<w:keepLines/>")
    if page_break_before:
        ppr_parts.append("<w:pageBreakBefore/>")
    ppr_parts.append("<w:widowControl/>")
    ppr_parts.append(
        f'<w:spacing w:before="{pt_to_twips(before_pt)}" '
        f'w:after="{pt_to_twips(after_pt)}" '
        f'w:line="{line_mult_to_240(line_mult)}" w:lineRule="auto"/>'
    )
    ind_attrs = [
        f'w:left="{pt_to_twips(left_pt)}"',
        f'w:right="{pt_to_twips(right_pt)}"',
    ]
    if hanging_pt > 0:
        ind_attrs.append(f'w:hanging="{pt_to_twips(hanging_pt)}"')
    else:
        ind_attrs.append(f'w:firstLine="{pt_to_twips(first_line_pt)}"')
    ppr_parts.append(f'<w:ind {" ".join(ind_attrs)}/>')
    ppr_parts.append(f'<w:jc w:val="{attr_escape(jc)}"/>')
    ppr_parts.append("</w:pPr>")

    run_xmls: list[str] = []
    for r in runs:
        if "raw_xml" in r:
            run_xmls.append(r["raw_xml"])
            continue
        run_xmls.append(
            build_run_xml(
                text=str(r.get("text", "")),
                size_pt=float(r.get("size_pt", default_size_pt)),
                color=str(r.get("color", default_color)),
                bold=bool(r.get("bold", False)),
                italic=bool(r.get("italic", False)),
                vert_align=r.get("vert_align"),
            )
        )
    return f"<w:p>{''.join(ppr_parts)}{''.join(run_xmls)}</w:p>"


def build_three_line_table_xml(
    headers: list[str],
    rows: list[list[str]],
    text_width_twips: int,
    col_widths_pct: list[float] | None = None,
    col_align: list[str] | None = None,
    font_size_pt: float = 9.0,
) -> str:
    """Build a strict academic three-line table (1.0 pt top/bottom, 0.75 pt midrule).

    Precedence-safe across Word, LibreOffice, and WPS:
    - Table borders: top=1.0 pt (sz=8), bottom=1.0 pt (sz=8), left/right/insideH/insideV=none
    - Row 0 header cells: top=1.0 pt (sz=8), bottom=0.75 pt (sz=6), left/right=none
    - Middle body rows (1..N-2): omit top & bottom so Row 0's 0.75 pt bottom is never overwritten
    - Final body row (N-1): omit top, bottom=1.0 pt (sz=8), left/right=none
    - Pure white fill (no <w:shd>), bold header row with <w:tblHeader/>, <w:cantSplit/> on all rows
    """
    n_cols = len(headers)
    if n_cols == 0:
        raise ValueError("Table headers must contain at least one column.")

    if col_widths_pct and len(col_widths_pct) == n_cols and sum(col_widths_pct) > 0:
        total_pct = float(sum(col_widths_pct))
        col_twips = [
            max(400, int(round(text_width_twips * (p / total_pct))))
            for p in col_widths_pct
        ]
    else:
        base_w = text_width_twips // n_cols
        col_twips = [base_w] * n_cols
    col_twips[-1] += text_width_twips - sum(col_twips)

    aligns = [
        (col_align[i] if col_align and i < len(col_align) and col_align[i] in ("left", "center", "right", "both") else "left")
        for i in range(n_cols)
    ]

    grid_cols = "".join(f'<w:gridCol w:w="{w}"/>' for w in col_twips)

    tbl_pr = (
        "<w:tblPr>"
        '<w:tblStyle w:val="TableNormal"/>'
        f'<w:tblW w:w="{text_width_twips}" w:type="dxa"/>'
        '<w:jc w:val="center"/>'
        "<w:tblBorders>"
        '<w:top w:val="single" w:sz="8" w:space="0" w:color="000000"/>'
        '<w:left w:val="none" w:sz="0" w:space="0" w:color="auto"/>'
        '<w:bottom w:val="single" w:sz="8" w:space="0" w:color="000000"/>'
        '<w:right w:val="none" w:sz="0" w:space="0" w:color="auto"/>'
        '<w:insideH w:val="none" w:sz="0" w:space="0" w:color="auto"/>'
        '<w:insideV w:val="none" w:sz="0" w:space="0" w:color="auto"/>'
        "</w:tblBorders>"
        '<w:tblLayout w:type="fixed"/>'
        "<w:tblCellMar>"
        '<w:top w:w="60" w:type="dxa"/>'
        '<w:left w:w="100" w:type="dxa"/>'
        '<w:bottom w:w="60" w:type="dxa"/>'
        '<w:right w:w="100" w:type="dxa"/>'
        "</w:tblCellMar>"
        "</w:tblPr>"
    )

    tr_xmls: list[str] = []

    # Row 0: Header row
    hdr_cells: list[str] = []
    for col_idx, cell_text in enumerate(headers):
        runs = parse_inline_spans(
            str(cell_text),
            base_bold=True,
            base_italic=False,
            base_color=BLACK_HEX,
            base_size_pt=font_size_pt,
        )
        p_xml = build_paragraph_xml(
            runs=runs,
            jc=aligns[col_idx],
            before_pt=1.0,
            after_pt=1.0,
            line_mult=1.05,
            default_size_pt=font_size_pt,
            default_color=BLACK_HEX,
        )
        bottom_sz = "8" if len(rows) == 0 else "6"
        tc_pr = (
            "<w:tcPr>"
            f'<w:tcW w:w="{col_twips[col_idx]}" w:type="dxa"/>'
            "<w:tcBorders>"
            '<w:top w:val="single" w:sz="8" w:space="0" w:color="000000"/>'
            '<w:left w:val="none" w:sz="0" w:space="0" w:color="auto"/>'
            f'<w:bottom w:val="single" w:sz="{bottom_sz}" w:space="0" w:color="000000"/>'
            '<w:right w:val="none" w:sz="0" w:space="0" w:color="auto"/>'
            "</w:tcBorders>"
            '<w:vAlign w:val="center"/>'
            "</w:tcPr>"
        )
        hdr_cells.append(f"<w:tc>{tc_pr}{p_xml}</w:tc>")
    tr_xmls.append(
        "<w:tr><w:trPr><w:cantSplit/><w:tblHeader/></w:trPr>"
        + "".join(hdr_cells)
        + "</w:tr>"
    )

    # Rows 1..N-1: Body rows
    n_rows = len(rows)
    for r_idx, row in enumerate(rows):
        padded = list(row[:n_cols]) + [""] * max(0, n_cols - len(row))
        is_last = r_idx == n_rows - 1
        bdr_parts = ['<w:left w:val="none" w:sz="0" w:space="0" w:color="auto"/>']
        if is_last:
            bdr_parts.append(
                '<w:bottom w:val="single" w:sz="8" w:space="0" w:color="000000"/>'
            )
        bdr_parts.append('<w:right w:val="none" w:sz="0" w:space="0" w:color="auto"/>')
        tc_borders_xml = f"<w:tcBorders>{''.join(bdr_parts)}</w:tcBorders>"

        body_cells: list[str] = []
        for col_idx, cell_text in enumerate(padded):
            runs = parse_inline_spans(
                str(cell_text),
                base_bold=False,
                base_italic=False,
                base_color=BLACK_HEX,
                base_size_pt=font_size_pt,
            )
            p_xml = build_paragraph_xml(
                runs=runs,
                jc=aligns[col_idx],
                before_pt=1.0,
                after_pt=1.0,
                line_mult=1.05,
                default_size_pt=font_size_pt,
                default_color=BLACK_HEX,
            )
            tc_pr = (
                "<w:tcPr>"
                f'<w:tcW w:w="{col_twips[col_idx]}" w:type="dxa"/>'
                f"{tc_borders_xml}"
                '<w:vAlign w:val="center"/>'
                "</w:tcPr>"
            )
            body_cells.append(f"<w:tc>{tc_pr}{p_xml}</w:tc>")
        tr_xmls.append(
            "<w:tr><w:trPr><w:cantSplit/></w:trPr>"
            + "".join(body_cells)
            + "</w:tr>"
        )

    return f"<w:tbl>{tbl_pr}<w:tblGrid>{grid_cols}</w:tblGrid>{''.join(tr_xmls)}</w:tbl>"


def build_inline_image_drawing_xml(
    rel_id: str,
    doc_pr_id: int,
    name: str,
    descr: str,
    cx_emu: int,
    cy_emu: int,
) -> str:
    """Build a valid DrawingML inline <w:drawing> run with locked aspect ratio."""
    safe_name = attr_escape(name)
    safe_descr = attr_escape(descr)
    return (
        "<w:r>"
        "<w:drawing>"
        '<wp:inline distT="0" distB="0" distL="0" distR="0">'
        f'<wp:extent cx="{cx_emu}" cy="{cy_emu}"/>'
        '<wp:effectExtent l="0" t="0" r="0" b="0"/>'
        f'<wp:docPr id="{doc_pr_id}" name="{safe_name}" descr="{safe_descr}"/>'
        "<wp:cNvGraphicFramePr>"
        '<a:graphicFrameLocks noChangeAspect="1"/>'
        "</wp:cNvGraphicFramePr>"
        "<a:graphic>"
        '<a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture">'
        "<pic:pic>"
        "<pic:nvPicPr>"
        f'<pic:cNvPr id="{doc_pr_id}" name="{safe_name}" descr="{safe_descr}"/>'
        "<pic:cNvPicPr>"
        '<a:picLocks noChangeAspect="1" noChangeArrowheads="1"/>'
        "</pic:cNvPicPr>"
        "</pic:nvPicPr>"
        "<pic:blipFill>"
        f'<a:blip r:embed="{attr_escape(rel_id)}"/>'
        "<a:stretch><a:fillRect/></a:stretch>"
        "</pic:blipFill>"
        "<pic:spPr>"
        "<a:xfrm>"
        '<a:off x="0" y="0"/>'
        f'<a:ext cx="{cx_emu}" cy="{cy_emu}"/>'
        "</a:xfrm>"
        '<a:prstGeom prst="rect"><a:avLst/></a:prstGeom>'
        "</pic:spPr>"
        "</pic:pic>"
        "</a:graphicData>"
        "</a:graphic>"
        "</wp:inline>"
        "</w:drawing>"
        "</w:r>"
    )


# ---------------------------------------------------------------------------
# Package Assembler (OOXML ZIP Writer)
# ---------------------------------------------------------------------------

class DocxAssembler:
    """Collects body blocks, media assets, and page setup, then writes .docx."""

    def __init__(
        self,
        paper: str,
        margins_pt: tuple[float, float, float, float],
        default_size_pt: float,
        title: str = "",
        author: str = "",
        base_dir: Path | None = None,
    ) -> None:
        paper_key = paper.strip().lower().replace("-", "_")
        if paper_key not in PAPER_PROFILES:
            raise ValueError(
                f"Unsupported paper size '{paper}'. Use 'a4', 'letter', or 'letter_compact'."
            )
        self.page_w_twips, self.page_h_twips, _ = PAPER_PROFILES[paper_key]
        (
            self.margin_top_pt,
            self.margin_bottom_pt,
            self.margin_left_pt,
            self.margin_right_pt,
        ) = margins_pt
        self.default_size_pt = default_size_pt
        self.title = title
        self.author = author
        self.base_dir = base_dir or Path.cwd()

        self.body_blocks: list[str] = []
        self.media_items: list[dict[str, Any]] = []
        self._next_rid = 3  # rId1 = styles.xml, rId2 = settings.xml
        self._next_docpr = 1

    @property
    def text_width_twips(self) -> int:
        return (
            self.page_w_twips
            - pt_to_twips(self.margin_left_pt)
            - pt_to_twips(self.margin_right_pt)
        )

    @property
    def text_width_cm(self) -> float:
        return (self.text_width_twips / TWIPS_PER_PT) * (2.54 / 72.0)

    def add_paragraph(
        self,
        text: str = "",
        *,
        runs: list[dict[str, Any]] | None = None,
        jc: str = "both",
        before_pt: float = 0.0,
        after_pt: float = 0.0,
        line_mult: float = 1.15,
        left_pt: float = 0.0,
        right_pt: float = 0.0,
        first_line_pt: float = 0.0,
        hanging_pt: float = 0.0,
        size_pt: float | None = None,
        color: str = BLACK_HEX,
        bold: bool = False,
        italic: bool = False,
        keep_next: bool = False,
        keep_lines: bool = False,
        page_break_before: bool = False,
        parse_markup: bool = True,
    ) -> None:
        eff_size = self.default_size_pt if size_pt is None else size_pt
        if runs is None:
            if parse_markup:
                runs = parse_inline_spans(
                    text,
                    base_bold=bold,
                    base_italic=italic,
                    base_color=color,
                    base_size_pt=eff_size,
                )
            else:
                runs = [
                    {
                        "text": text,
                        "bold": bold,
                        "italic": italic,
                        "color": color,
                        "size_pt": eff_size,
                    }
                ]
        if not runs:
            return
        self.body_blocks.append(
            build_paragraph_xml(
                runs=runs,
                jc=jc,
                before_pt=before_pt,
                after_pt=after_pt,
                line_mult=line_mult,
                left_pt=left_pt,
                right_pt=right_pt,
                first_line_pt=first_line_pt,
                hanging_pt=hanging_pt,
                keep_next=keep_next,
                keep_lines=keep_lines,
                page_break_before=page_break_before,
                default_size_pt=eff_size,
                default_color=color,
            )
        )

    def add_table(
        self,
        headers: list[str],
        rows: list[list[str]],
        caption: str | None = None,
        note: str | None = None,
        col_widths_pct: list[float] | None = None,
        col_align: list[str] | None = None,
        font_size_pt: float = 9.0,
        caption_size_pt: float = 10.5,
    ) -> None:
        if caption:
            m = re.match(r"^(Table\s+[A-Za-z0-9.\-]+[:.]?)\s+(.*)$", caption.strip())
            if m:
                cap_runs = [
                    {
                        "text": m.group(1) + " ",
                        "bold": True,
                        "italic": False,
                        "color": BLACK_HEX,
                        "size_pt": caption_size_pt,
                    }
                ] + parse_inline_spans(
                    m.group(2),
                    base_bold=False,
                    base_italic=False,
                    base_color=BLACK_HEX,
                    base_size_pt=caption_size_pt,
                )
            else:
                cap_runs = parse_inline_spans(
                    caption.strip(),
                    base_bold=True,
                    base_italic=False,
                    base_color=BLACK_HEX,
                    base_size_pt=caption_size_pt,
                )
            self.add_paragraph(
                runs=cap_runs,
                jc="left",
                before_pt=6.0,
                after_pt=3.0,
                line_mult=1.10,
                keep_next=True,
                size_pt=caption_size_pt,
            )

        tbl_xml = build_three_line_table_xml(
            headers=headers,
            rows=rows,
            text_width_twips=self.text_width_twips,
            col_widths_pct=col_widths_pct,
            col_align=col_align,
            font_size_pt=font_size_pt,
        )
        self.body_blocks.append(tbl_xml)

        if note:
            note_txt = note.strip()
            if not note_txt.lower().startswith("note:"):
                note_txt = f"Note: {note_txt}"
            self.add_paragraph(
                note_txt,
                jc="left",
                before_pt=2.0,
                after_pt=6.0,
                line_mult=1.05,
                size_pt=font_size_pt,
                color=BLACK_HEX,
            )

    def add_figure(
        self,
        image_path_str: str,
        caption: str | None = None,
        width_cm: float | None = None,
        max_height_cm: float = 18.5,
        align: str = "center",
        alt_text: str | None = None,
        caption_size_pt: float = 10.5,
    ) -> None:
        img_path = Path(image_path_str)
        if not img_path.is_absolute():
            candidate = self.base_dir / img_path
            if candidate.exists():
                img_path = candidate
        if not img_path.exists():
            raise FileNotFoundError(f"Embedded figure not found: {img_path}")

        w_px, h_px, ext = read_image_dimensions(img_path)
        max_w_cm = self.text_width_cm
        requested_w = 14.0 if width_cm is None else float(width_cm)
        target_w_cm = min(requested_w, max_w_cm)
        target_h_cm = target_w_cm * (h_px / w_px)
        if target_h_cm > max_height_cm:
            scale = max_height_cm / target_h_cm
            target_w_cm *= scale
            target_h_cm *= scale

        cx_emu = max(1, int(round(target_w_cm * EMU_PER_CM)))
        cy_emu = max(1, int(round(target_h_cm * EMU_PER_CM)))

        rid = f"rId{self._next_rid}"
        self._next_rid += 1
        img_index = len(self.media_items) + 1
        media_rel = f"media/image{img_index}.{ext}"
        doc_pr_id = self._next_docpr
        self._next_docpr += 1

        self.media_items.append(
            {
                "rid": rid,
                "target": media_rel,
                "ext": ext,
                "bytes": img_path.read_bytes(),
            }
        )

        drawing_run = build_inline_image_drawing_xml(
            rel_id=rid,
            doc_pr_id=doc_pr_id,
            name=f"image{img_index}.{ext}",
            descr=alt_text or caption or img_path.name,
            cx_emu=cx_emu,
            cy_emu=cy_emu,
        )
        self.add_paragraph(
            runs=[{"raw_xml": drawing_run}],
            jc=align if align in ("left", "center", "right") else "center",
            before_pt=6.0,
            after_pt=3.0 if caption else 7.0,
            line_mult=1.0,
            keep_next=bool(caption),
        )

        if caption:
            m = re.match(
                r"^(Fig(?:ure)?\.?\s+[A-Za-z0-9.\-]+[:.]?)\s+(.*)$", caption.strip()
            )
            if m:
                cap_runs = [
                    {
                        "text": m.group(1) + " ",
                        "bold": True,
                        "italic": False,
                        "color": BLACK_HEX,
                        "size_pt": caption_size_pt,
                    }
                ] + parse_inline_spans(
                    m.group(2),
                    base_bold=False,
                    base_italic=False,
                    base_color=BLACK_HEX,
                    base_size_pt=caption_size_pt,
                )
            else:
                cap_runs = parse_inline_spans(
                    caption.strip(),
                    base_bold=False,
                    base_italic=False,
                    base_color=BLACK_HEX,
                    base_size_pt=caption_size_pt,
                )
            self.add_paragraph(
                runs=cap_runs,
                jc="both",
                before_pt=0.0,
                after_pt=7.0,
                line_mult=1.10,
                size_pt=caption_size_pt,
            )

    def _build_content_types_xml(self) -> str:
        exts = sorted({m["ext"] for m in self.media_items})
        ext_defaults: list[str] = [
            '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>',
            '<Default Extension="xml" ContentType="application/xml"/>',
        ]
        mime_map = {
            "png": "image/png",
            "jpg": "image/jpeg",
            "jpeg": "image/jpeg",
        }
        for ext in exts:
            ext_defaults.append(
                f'<Default Extension="{ext}" ContentType="{mime_map[ext]}"/>'
            )
        return (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
            + "".join(ext_defaults)
            + '<Override PartName="/word/document.xml" '
            'ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>'
            '<Override PartName="/word/styles.xml" '
            'ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>'
            '<Override PartName="/word/settings.xml" '
            'ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.settings+xml"/>'
            '<Override PartName="/docProps/core.xml" '
            'ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>'
            '<Override PartName="/docProps/app.xml" '
            'ContentType="application/vnd.openxmlformats-officedocument.extended-properties+xml"/>'
            "</Types>"
        )

    def _build_root_rels_xml(self) -> str:
        return (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            '<Relationship Id="rId1" '
            'Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" '
            'Target="word/document.xml"/>'
            '<Relationship Id="rId2" '
            'Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" '
            'Target="docProps/core.xml"/>'
            '<Relationship Id="rId3" '
            'Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/extended-properties" '
            'Target="docProps/app.xml"/>'
            "</Relationships>"
        )

    def _build_doc_rels_xml(self) -> str:
        rels = [
            '<Relationship Id="rId1" '
            'Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" '
            'Target="styles.xml"/>',
            '<Relationship Id="rId2" '
            'Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/settings" '
            'Target="settings.xml"/>',
        ]
        for m in self.media_items:
            rels.append(
                f'<Relationship Id="{m["rid"]}" '
                'Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" '
                f'Target="{m["target"]}"/>'
            )
        return (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            + "".join(rels)
            + "</Relationships>"
        )

    def _build_styles_xml(self) -> str:
        sz = pt_to_half_pt(self.default_size_pt)
        return (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            f'<w:styles xmlns:w="{W_NS}">'
            "<w:docDefaults>"
            "<w:rPrDefault>"
            "<w:rPr>"
            f'<w:rFonts w:ascii="{FONT_NAME}" w:hAnsi="{FONT_NAME}" '
            f'w:eastAsia="{FONT_NAME}" w:cs="{FONT_NAME}"/>'
            f'<w:color w:val="{BLACK_HEX}"/>'
            f'<w:sz w:val="{sz}"/><w:szCs w:val="{sz}"/>'
            '<w:lang w:val="en-US" w:eastAsia="en-US" w:bidi="en-US"/>'
            "</w:rPr>"
            "</w:rPrDefault>"
            "<w:pPrDefault>"
            "<w:pPr>"
            "<w:widowControl/>"
            '<w:spacing w:before="0" w:after="0" w:line="276" w:lineRule="auto"/>'
            '<w:ind w:left="0" w:right="0" w:firstLine="0"/>'
            '<w:jc w:val="both"/>'
            "</w:pPr>"
            "</w:pPrDefault>"
            "</w:docDefaults>"
            '<w:style w:type="paragraph" w:default="1" w:styleId="Normal">'
            '<w:name w:val="Normal"/>'
            "<w:qFormat/>"
            "<w:pPr>"
            "<w:widowControl/>"
            '<w:spacing w:before="0" w:after="0" w:line="276" w:lineRule="auto"/>'
            '<w:ind w:left="0" w:right="0" w:firstLine="0"/>'
            '<w:jc w:val="both"/>'
            "</w:pPr>"
            "<w:rPr>"
            f'<w:rFonts w:ascii="{FONT_NAME}" w:hAnsi="{FONT_NAME}" '
            f'w:eastAsia="{FONT_NAME}" w:cs="{FONT_NAME}"/>'
            f'<w:color w:val="{BLACK_HEX}"/>'
            f'<w:sz w:val="{sz}"/><w:szCs w:val="{sz}"/>'
            "</w:rPr>"
            "</w:style>"
            '<w:style w:type="table" w:default="1" w:styleId="TableNormal">'
            '<w:name w:val="Normal Table"/>'
            "<w:tblPr>"
            "<w:tblCellMar>"
            '<w:top w:w="60" w:type="dxa"/>'
            '<w:left w:w="100" w:type="dxa"/>'
            '<w:bottom w:w="60" w:type="dxa"/>'
            '<w:right w:w="100" w:type="dxa"/>'
            "</w:tblCellMar>"
            "</w:tblPr>"
            "</w:style>"
            "</w:styles>"
        )

    def _build_settings_xml(self) -> str:
        return (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            f'<w:settings xmlns:w="{W_NS}">'
            '<w:zoom w:percent="100"/>'
            '<w:defaultTabStop w:val="720"/>'
            '<w:characterSpacingControl w:val="doNotCompress"/>'
            "<w:compat>"
            '<w:compatSetting w:name="compatibilityMode" '
            'w:uri="http://schemas.microsoft.com/office/word" w:val="15"/>'
            "</w:compat>"
            "</w:settings>"
        )

    def _build_core_xml(self) -> str:
        now = _dt.datetime.now(_dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        safe_title = xml_escape(self.title)
        safe_author = xml_escape(self.author)
        return (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<cp:coreProperties '
            'xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" '
            'xmlns:dc="http://purl.org/dc/elements/1.1/" '
            'xmlns:dcterms="http://purl.org/dc/terms/" '
            'xmlns:dcmitype="http://purl.org/dc/dcmitype/" '
            'xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">'
            f"<dc:title>{safe_title}</dc:title>"
            f"<dc:creator>{safe_author}</dc:creator>"
            f"<cp:lastModifiedBy>{safe_author}</cp:lastModifiedBy>"
            f'<dcterms:created xsi:type="dcterms:W3CDTF">{now}</dcterms:created>'
            f'<dcterms:modified xsi:type="dcterms:W3CDTF">{now}</dcterms:modified>'
            "</cp:coreProperties>"
        )

    def _build_app_xml(self) -> str:
        return (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties">'
            "<Application>Microsoft Office Word</Application>"
            "<DocSecurity>0</DocSecurity>"
            "</Properties>"
        )

    def _build_document_xml(self) -> str:
        sect_pr = (
            "<w:sectPr>"
            f'<w:pgSz w:w="{self.page_w_twips}" w:h="{self.page_h_twips}"/>'
            f'<w:pgMar w:top="{pt_to_twips(self.margin_top_pt)}" '
            f'w:right="{pt_to_twips(self.margin_right_pt)}" '
            f'w:bottom="{pt_to_twips(self.margin_bottom_pt)}" '
            f'w:left="{pt_to_twips(self.margin_left_pt)}" '
            'w:header="720" w:footer="720" w:gutter="0"/>'
            '<w:cols w:space="720"/>'
            "</w:sectPr>"
        )
        return (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            f'<w:document xmlns:w="{W_NS}" xmlns:r="{R_NS}" '
            f'xmlns:wp="{WP_NS}" xmlns:a="{A_NS}" xmlns:pic="{PIC_NS}">'
            "<w:body>"
            + "".join(self.body_blocks)
            + sect_pr
            + "</w:body>"
            "</w:document>"
        )

    def write(self, output_path: Path) -> None:
        xml_parts = {
            "[Content_Types].xml": self._build_content_types_xml(),
            "_rels/.rels": self._build_root_rels_xml(),
            "word/_rels/document.xml.rels": self._build_doc_rels_xml(),
            "word/styles.xml": self._build_styles_xml(),
            "word/settings.xml": self._build_settings_xml(),
            "docProps/core.xml": self._build_core_xml(),
            "docProps/app.xml": self._build_app_xml(),
            "word/document.xml": self._build_document_xml(),
        }
        for part_name, content in xml_parts.items():
            try:
                ET.fromstring(content.encode("utf-8"))
            except ET.ParseError as exc:
                raise RuntimeError(f"Generated invalid XML for {part_name}: {exc}") from exc

        output_path.parent.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(output_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
            for part_name, content in xml_parts.items():
                zf.writestr(part_name, content.encode("utf-8"))
            for m in self.media_items:
                zf.writestr(f"word/{m['target']}", m["bytes"])


# ---------------------------------------------------------------------------
# Signature & Margin Helpers
# ---------------------------------------------------------------------------

def _normalize_signature_lines(sig: Any) -> list[str]:
    if not sig:
        return []
    if isinstance(sig, str):
        return [ln.strip() for ln in sig.splitlines() if ln.strip()]
    if isinstance(sig, list):
        return [str(ln).strip() for ln in sig if str(ln).strip()]
    if isinstance(sig, dict):
        lines: list[str] = []
        name = str(sig.get("name", "")).strip()
        title = str(sig.get("title", "")).strip()
        is_corr = sig.get("corresponding", False)
        if name:
            name_line = f"{name}, {title}" if title else name
            if is_corr and "(corresponding author)" not in name_line.lower():
                name_line = f"{name_line} (Corresponding author)"
            lines.append(name_line)
        if sig.get("on_behalf"):
            lines.append(str(sig["on_behalf"]).strip())
        if sig.get("affiliation"):
            lines.append(str(sig["affiliation"]).strip())
        for aff in sig.get("affiliations", []) or []:
            if str(aff).strip():
                lines.append(str(aff).strip())
        if sig.get("address"):
            lines.append(str(sig["address"]).strip())
        if sig.get("email"):
            em = str(sig["email"]).strip()
            lines.append(
                em
                if em.lower().startswith("e-mail:") or em.lower().startswith("email:")
                else f"E-mail: {em}"
            )
        if sig.get("tel"):
            tel = str(sig["tel"]).strip()
            lines.append(tel if tel.lower().startswith("tel:") else f"Tel: {tel}")
        if sig.get("orcid"):
            orc = str(sig["orcid"]).strip()
            lines.append(orc if orc.lower().startswith("orcid:") else f"ORCID: {orc}")
        if sig.get("fax"):
            fax = str(sig["fax"]).strip()
            lines.append(fax if fax.lower().startswith("fax:") else f"Fax: {fax}")
        return lines
    return []


def _resolve_margins(
    spec: dict[str, Any],
    paper: str,
) -> tuple[float, float, float, float]:
    paper_key = paper.strip().lower().replace("-", "_")
    default_margins = PAPER_PROFILES.get(paper_key, PAPER_PROFILES["a4"])[2]
    m = spec.get("margins")
    if not m:
        return default_margins
    if isinstance(m, str):
        key = m.strip().lower().replace("-", "_")
        if key == "standard":
            return (72.0, 72.0, 72.0, 72.0)
        if key in ("wide_sides", "wide"):
            return (72.0, 72.0, 90.0, 90.0)
        if key == "letter_compact":
            return (65.2, 65.2, 90.0, 90.0)
    if isinstance(m, dict):
        return (
            float(m.get("top_pt", default_margins[0])),
            float(m.get("bottom_pt", default_margins[1])),
            float(m.get("left_pt", default_margins[2])),
            float(m.get("right_pt", default_margins[3])),
        )
    return default_margins


# ---------------------------------------------------------------------------
# Mode 1: Initial Submission Cover Letter
# ---------------------------------------------------------------------------

def build_initial_cover_letter(
    spec: dict[str, Any],
    output_path: Path,
    *,
    paper_override: str | None = None,
    base_dir: Path | None = None,
) -> None:
    paper = paper_override or str(spec.get("paper", "a4"))
    margins = _resolve_margins(spec, paper)
    font_size = float(spec.get("font_size_pt", 11.0))
    meta = spec.get("metadata") or {}

    doc = DocxAssembler(
        paper=paper,
        margins_pt=margins,
        default_size_pt=font_size,
        title=str(meta.get("title") or spec.get("manuscript_title") or "Initial Submission Cover Letter"),
        author=str(meta.get("author") or ""),
        base_dir=base_dir,
    )

    # Part 1a: Date line
    date_str = str(spec.get("date", "")).strip()
    if date_str:
        doc.add_paragraph(
            date_str,
            jc="left",
            before_pt=0.0,
            after_pt=6.0,
            line_mult=1.15,
            keep_next=True,
        )

    # Part 1b: Recipient / Journal header
    recipient = spec.get("recipient")
    recipient_lines: list[tuple[str, bool, bool]] = []
    if isinstance(recipient, dict):
        if recipient.get("name"):
            recipient_lines.append((str(recipient["name"]).strip(), False, False))
        if recipient.get("role"):
            recipient_lines.append((str(recipient["role"]).strip(), False, False))
        if recipient.get("journal"):
            recipient_lines.append((str(recipient["journal"]).strip(), False, True))
    elif isinstance(recipient, list):
        clean_r = [str(x).strip() for x in recipient if str(x).strip()]
        for idx, line in enumerate(clean_r):
            is_last = idx == len(clean_r) - 1
            recipient_lines.append((line, False, is_last and "*" not in line))
    elif isinstance(recipient, str) and recipient.strip():
        clean_r = [ln.strip() for ln in recipient.splitlines() if ln.strip()]
        for idx, line in enumerate(clean_r):
            is_last = idx == len(clean_r) - 1
            recipient_lines.append((line, False, is_last and "*" not in line))

    for idx, (line_txt, is_b, is_i) in enumerate(recipient_lines):
        is_last = idx == len(recipient_lines) - 1
        doc.add_paragraph(
            line_txt,
            jc="left",
            before_pt=0.0,
            after_pt=8.0 if is_last else 1.0,
            line_mult=1.10,
            bold=is_b,
            italic=is_i,
            keep_next=True,
        )

    # Optional bold subject/title line
    subject = spec.get("subject") or spec.get("title_line")
    if isinstance(subject, dict):
        lbl = str(subject.get("label", "Manuscript Title:")).strip()
        val = str(subject.get("value", "")).strip()
        if val:
            doc.add_paragraph(
                runs=[
                    {"text": lbl + " ", "bold": True, "italic": False, "color": BLACK_HEX, "size_pt": font_size},
                    {"text": val, "bold": bool(subject.get("bold_value", True)), "italic": False, "color": BLACK_HEX, "size_pt": font_size},
                ],
                jc="left",
                before_pt=0.0,
                after_pt=6.0,
                line_mult=1.15,
                keep_next=True,
            )
    elif isinstance(subject, str) and subject.strip():
        doc.add_paragraph(
            subject.strip(),
            jc="left",
            before_pt=0.0,
            after_pt=6.0,
            line_mult=1.15,
            bold=True,
            keep_next=True,
        )

    # Part 2: Salutation
    salutation = str(spec.get("salutation", "Dear Editor,")).strip()
    if salutation:
        doc.add_paragraph(
            salutation,
            jc="left",
            before_pt=0.0,
            after_pt=6.0,
            line_mult=1.15,
            keep_next=True,
        )

    # Parts 3 & 4: Opening + Scientific Value & Fit body paragraphs
    body_paras: list[str] = []
    if spec.get("opening"):
        body_paras.append(str(spec["opening"]).strip())
    for p in spec.get("body_paragraphs", []) or []:
        if str(p).strip():
            body_paras.append(str(p).strip())
    if not body_paras:
        for p in spec.get("paragraphs", []) or []:
            if str(p).strip():
                body_paras.append(str(p).strip())

    for para in body_paras:
        doc.add_paragraph(
            para,
            jc="both",
            before_pt=0.0,
            after_pt=6.0,
            line_mult=1.15,
        )

    # Optional Part 4D: Referees
    referees = spec.get("referees") or []
    if referees:
        ref_heading = str(spec.get("referees_heading", "Suggested Referees:")).strip()
        doc.add_paragraph(
            ref_heading,
            jc="left",
            before_pt=2.0,
            after_pt=3.0,
            line_mult=1.10,
            bold=True,
            keep_next=True,
        )
        for idx, ref in enumerate(referees):
            if isinstance(ref, dict):
                parts = [str(ref.get("name", "")).strip()]
                if ref.get("affiliation"):
                    parts.append(str(ref["affiliation"]).strip())
                if ref.get("email"):
                    parts.append(f"E-mail: {str(ref['email']).strip()}")
                line = ", ".join([p for p in parts if p])
                if ref.get("rationale"):
                    line = f"{line} ({str(ref['rationale']).strip()})"
            else:
                line = str(ref).strip()
            is_last = idx == len(referees) - 1
            doc.add_paragraph(
                line,
                jc="left",
                before_pt=0.0,
                after_pt=6.0 if is_last else 2.0,
                line_mult=1.10,
                keep_lines=True,
            )

    # Part 5: Mandatory Journal Declarations
    declarations = spec.get("declarations")
    if isinstance(declarations, str) and declarations.strip():
        doc.add_paragraph(
            declarations.strip(),
            jc="both",
            before_pt=0.0,
            after_pt=6.0,
            line_mult=1.15,
        )
    elif isinstance(declarations, list):
        joined = " ".join(str(x).strip() for x in declarations if str(x).strip())
        if joined:
            doc.add_paragraph(
                joined,
                jc="both",
                before_pt=0.0,
                after_pt=6.0,
                line_mult=1.15,
            )

    # Part 6a: Closing sentence
    closing = str(spec.get("closing", "")).strip()
    if closing:
        doc.add_paragraph(
            closing,
            jc="both",
            before_pt=0.0,
            after_pt=6.0,
            line_mult=1.15,
            keep_next=True,
        )

    # Part 6b: Complimentary close
    sign_off = str(spec.get("sign_off", "Sincerely,")).strip()
    if sign_off:
        doc.add_paragraph(
            sign_off,
            jc="left",
            before_pt=4.0,
            after_pt=5.0,
            line_mult=1.15,
            keep_next=True,
        )

    # Part 6c: Signature stack (bold name line, regular contact lines)
    sig_lines = _normalize_signature_lines(spec.get("signature"))
    for idx, line in enumerate(sig_lines):
        is_first = idx == 0
        is_last = idx == len(sig_lines) - 1
        doc.add_paragraph(
            line,
            jc="left",
            before_pt=0.0,
            after_pt=0.0 if is_last else 1.0,
            line_mult=1.10,
            bold=is_first,
            keep_next=not is_last,
        )

    doc.write(output_path)


# ---------------------------------------------------------------------------
# Mode 2: Revision Cover Letter
# ---------------------------------------------------------------------------

def build_revision_cover_letter(
    spec: dict[str, Any],
    output_path: Path,
    *,
    paper_override: str | None = None,
    base_dir: Path | None = None,
) -> None:
    paper = paper_override or str(spec.get("paper", "a4"))
    margins = _resolve_margins(spec, paper)
    font_size = float(spec.get("font_size_pt", 12.0))
    meta = spec.get("metadata") or {}

    ms_id = str(spec.get("manuscript_id", "")).strip()
    ms_title = str(spec.get("manuscript_title") or spec.get("title") or "").strip()
    journal = str(spec.get("journal", "")).strip()

    doc = DocxAssembler(
        paper=paper,
        margins_pt=margins,
        default_size_pt=font_size,
        title=str(meta.get("title") or ms_title or "Revision Cover Letter"),
        author=str(meta.get("author") or ""),
        base_dir=base_dir,
    )

    # Bold Manuscript ID & Title Banner (zero shading)
    header_banner = spec.get("header_banner")
    if isinstance(header_banner, list) and header_banner:
        clean_b = [str(x).strip() for x in header_banner if str(x).strip()]
        for idx, line in enumerate(clean_b):
            doc.add_paragraph(
                line,
                jc="left",
                before_pt=0.0,
                after_pt=9.0 if idx == len(clean_b) - 1 else 3.0,
                line_mult=1.15,
                bold=True,
                keep_next=True,
            )
    elif isinstance(header_banner, str) and header_banner.strip():
        doc.add_paragraph(
            header_banner.strip(),
            jc="left",
            before_pt=0.0,
            after_pt=9.0,
            line_mult=1.15,
            bold=True,
            keep_next=True,
        )
    else:
        banner_lines: list[list[dict[str, Any]]] = []
        if ms_id:
            banner_lines.append(
                [
                    {
                        "text": f"Re: Revision of Manuscript {ms_id}",
                        "bold": True,
                        "italic": False,
                        "color": BLACK_HEX,
                        "size_pt": font_size,
                    }
                ]
            )
        if ms_title:
            banner_lines.append(
                [
                    {
                        "text": "Title: ",
                        "bold": True,
                        "italic": False,
                        "color": BLACK_HEX,
                        "size_pt": font_size,
                    },
                    {
                        "text": ms_title,
                        "bold": True,
                        "italic": False,
                        "color": BLACK_HEX,
                        "size_pt": font_size,
                    },
                ]
            )
        if journal:
            banner_lines.append(
                [
                    {
                        "text": "Journal: ",
                        "bold": True,
                        "italic": False,
                        "color": BLACK_HEX,
                        "size_pt": font_size,
                    },
                    {
                        "text": journal,
                        "bold": False,
                        "italic": True,
                        "color": BLACK_HEX,
                        "size_pt": font_size,
                    },
                ]
            )
        for idx, runs in enumerate(banner_lines):
            doc.add_paragraph(
                runs=runs,
                jc="left",
                before_pt=0.0,
                after_pt=9.0 if idx == len(banner_lines) - 1 else 3.0,
                line_mult=1.15,
                keep_next=True,
            )

    # Optional Date line
    date_str = str(spec.get("date", "")).strip()
    if date_str:
        doc.add_paragraph(
            date_str,
            jc="left",
            before_pt=0.0,
            after_pt=7.0,
            line_mult=1.15,
            keep_next=True,
        )

    # Salutation
    salutation = str(spec.get("salutation", "Dear Editor,")).strip()
    if salutation:
        doc.add_paragraph(
            salutation,
            jc="left",
            before_pt=0.0,
            after_pt=7.0,
            line_mult=1.15,
            keep_next=True,
        )

    # Opening paragraph
    opening = str(spec.get("opening", "")).strip()
    if opening:
        doc.add_paragraph(
            opening,
            jc="both",
            before_pt=0.0,
            after_pt=7.0,
            line_mult=1.15,
        )

    # Body paragraphs
    for para in spec.get("body_paragraphs", []) or []:
        if str(para).strip():
            doc.add_paragraph(
                str(para).strip(),
                jc="both",
                before_pt=0.0,
                after_pt=7.0,
                line_mult=1.15,
            )

    # Optional itemized major changes (18 pt hanging indent, bold anchors)
    major_changes = spec.get("major_changes") or []
    if major_changes:
        mc_intro = str(
            spec.get(
                "major_changes_intro",
                "The primary substantive revisions are summarized below:",
            )
        ).strip()
        if mc_intro:
            doc.add_paragraph(
                mc_intro,
                jc="both",
                before_pt=0.0,
                after_pt=5.0,
                line_mult=1.15,
                keep_next=True,
            )
        for idx, item in enumerate(major_changes, start=1):
            is_last = idx == len(major_changes)
            if isinstance(item, dict):
                label = str(item.get("label", f"Revision {idx}")).strip().rstrip(":")
                detail = str(item.get("detail", "")).strip()
                runs = [
                    {
                        "text": f"{idx}. {label}: ",
                        "bold": True,
                        "italic": False,
                        "color": BLACK_HEX,
                        "size_pt": font_size,
                    }
                ] + parse_inline_spans(
                    detail,
                    base_bold=False,
                    base_italic=False,
                    base_color=BLACK_HEX,
                    base_size_pt=font_size,
                )
                doc.add_paragraph(
                    runs=runs,
                    jc="both",
                    before_pt=0.0,
                    after_pt=7.0 if is_last else 5.0,
                    line_mult=1.15,
                    left_pt=18.0,
                    hanging_pt=18.0,
                )
            else:
                text = str(item).strip()
                if not re.match(r"^\d+[.)]\s+", text):
                    text = f"{idx}. {text}"
                doc.add_paragraph(
                    text,
                    jc="both",
                    before_pt=0.0,
                    after_pt=7.0 if is_last else 5.0,
                    line_mult=1.15,
                    left_pt=18.0,
                    hanging_pt=18.0,
                )

    # Optional revision package file manifest
    package_files = spec.get("package_files") or []
    if package_files:
        clean_files = [
            str(f).strip().rstrip(";.") for f in package_files if str(f).strip()
        ]
        if clean_files:
            enumerated = "; ".join(f"{i}) {f}" for i, f in enumerate(clean_files, start=1))
            manifest_lead = str(
                spec.get(
                    "package_files_intro",
                    "The following files are included in this revision package:",
                )
            ).strip()
            doc.add_paragraph(
                f"{manifest_lead} {enumerated}.",
                jc="both",
                before_pt=0.0,
                after_pt=7.0,
                line_mult=1.15,
            )

    # Closing paragraph
    closing = str(spec.get("closing", "")).strip()
    if closing:
        doc.add_paragraph(
            closing,
            jc="both",
            before_pt=0.0,
            after_pt=7.0,
            line_mult=1.15,
            keep_next=True,
        )

    # Sign-off & Signature stack
    sign_off = str(spec.get("sign_off", "Yours sincerely,")).strip()
    if sign_off:
        doc.add_paragraph(
            sign_off,
            jc="left",
            before_pt=5.0,
            after_pt=5.0,
            line_mult=1.15,
            keep_next=True,
        )

    sig_lines = _normalize_signature_lines(spec.get("signature"))
    for idx, line in enumerate(sig_lines):
        is_first = idx == 0
        is_last = idx == len(sig_lines) - 1
        doc.add_paragraph(
            line,
            jc="left",
            before_pt=0.0,
            after_pt=0.0 if is_last else 1.0,
            line_mult=1.10,
            bold=is_first,
            keep_next=not is_last,
        )

    doc.write(output_path)


# ---------------------------------------------------------------------------
# Mode 3: Point-by-Point Response to Reviewers
# ---------------------------------------------------------------------------

def _render_quote_block(
    doc: DocxAssembler,
    quote: dict[str, Any],
    blue_hex: str,
    quote_size_pt: float,
    body_size_pt: float,
) -> None:
    location = str(quote.get("location") or quote.get("label") or "").strip()
    text = str(quote.get("text", "")).strip()
    if location:
        loc_display = location if location.endswith(":") else f"{location}:"
        doc.add_paragraph(
            loc_display,
            jc="left",
            before_pt=3.0,
            after_pt=2.0,
            line_mult=1.15,
            left_pt=0.0,
            right_pt=0.0,
            size_pt=body_size_pt,
            color=blue_hex,
            bold=True,
            italic=False,
            keep_next=True,
        )
    if text:
        if not (
            (text.startswith("“") and text.endswith("”"))
            or (text.startswith('"') and text.endswith('"'))
        ):
            text = f"“{text}”"
        doc.add_paragraph(
            text,
            jc="both",
            before_pt=0.0,
            after_pt=5.0,
            line_mult=1.10,
            left_pt=18.0,
            right_pt=9.0,
            size_pt=quote_size_pt,
            color=blue_hex,
            bold=False,
            italic=True,
        )


def build_response_to_reviewers(
    spec: dict[str, Any],
    output_path: Path,
    *,
    paper_override: str | None = None,
    blue_theme_override: str | None = None,
    quote_size_override: float | None = None,
    base_dir: Path | None = None,
) -> None:
    paper = paper_override or str(spec.get("paper", "a4"))
    margins = _resolve_margins(spec, paper)
    theme_key = (
        blue_theme_override or str(spec.get("blue_theme", "modern"))
    ).strip().lower()
    if theme_key not in BLUE_THEMES:
        raise ValueError(
            f"Unsupported blue_theme '{theme_key}'. Use 'modern' (#002FFE) or 'classic' (#0070C0)."
        )
    blue_hex = BLUE_THEMES[theme_key]
    body_size = float(spec.get("body_size_pt", 10.5))
    heading_size = float(spec.get("heading_size_pt", 12.0))
    quote_size = (
        float(quote_size_override)
        if quote_size_override is not None
        else float(spec.get("quote_size_pt", 9.0))
    )
    meta = spec.get("metadata") or {}

    title = str(spec.get("title", "Point-by-Point Response to Reviewers")).strip()
    ms_id = str(spec.get("manuscript_id", "")).strip()
    ms_title = str(spec.get("manuscript_title", "")).strip()
    journal = str(spec.get("journal", "")).strip()
    rev_round = str(spec.get("revision_round", "")).strip()

    doc = DocxAssembler(
        paper=paper,
        margins_pt=margins,
        default_size_pt=body_size,
        title=str(meta.get("title") or title),
        author=str(meta.get("author") or ""),
        base_dir=base_dir,
    )

    # Document Title (12.0 pt Bold Black)
    doc.add_paragraph(
        title,
        jc="left",
        before_pt=0.0,
        after_pt=3.0,
        line_mult=1.15,
        size_pt=heading_size,
        color=BLACK_HEX,
        bold=True,
        keep_next=True,
    )

    # Manuscript Metadata Lines (10.5 pt Black with Bold labels)
    meta_rows: list[tuple[str, str, bool]] = []
    if ms_id:
        meta_rows.append(("Manuscript ID: ", ms_id, False))
    if ms_title:
        meta_rows.append(("Title: ", ms_title, False))
    if journal:
        meta_rows.append(("Journal: ", journal, True))
    if rev_round:
        meta_rows.append(("Revision Stage: ", rev_round, False))

    for idx, (lbl, val, val_italic) in enumerate(meta_rows):
        is_last = idx == len(meta_rows) - 1
        doc.add_paragraph(
            runs=[
                {"text": lbl, "bold": True, "italic": False, "color": BLACK_HEX, "size_pt": body_size},
                {"text": val, "bold": False, "italic": val_italic, "color": BLACK_HEX, "size_pt": body_size},
            ],
            jc="left",
            before_pt=0.0,
            after_pt=8.0 if is_last else 2.0,
            line_mult=1.15,
            size_pt=body_size,
            keep_next=True,
        )

    # Optional Opening Note
    opening_note = spec.get("opening_note")
    if isinstance(opening_note, dict):
        sal = str(opening_note.get("salutation", "")).strip()
        if sal:
            doc.add_paragraph(
                sal,
                jc="left",
                before_pt=2.0,
                after_pt=6.0,
                line_mult=1.15,
                size_pt=body_size,
                color=BLACK_HEX,
                keep_next=True,
            )
        for p in opening_note.get("paragraphs", []) or []:
            if str(p).strip():
                doc.add_paragraph(
                    str(p).strip(),
                    jc="both",
                    before_pt=0.0,
                    after_pt=6.0,
                    line_mult=1.15,
                    size_pt=body_size,
                    color=BLACK_HEX,
                )
        so = str(opening_note.get("sign_off", "")).strip()
        if so:
            doc.add_paragraph(
                so,
                jc="left",
                before_pt=2.0,
                after_pt=4.0,
                line_mult=1.10,
                size_pt=body_size,
                color=BLACK_HEX,
                keep_next=True,
            )
        sig_lines = _normalize_signature_lines(opening_note.get("signature"))
        for idx, line in enumerate(sig_lines):
            is_last = idx == len(sig_lines) - 1
            doc.add_paragraph(
                line,
                jc="left",
                before_pt=0.0,
                after_pt=8.0 if is_last else 1.0,
                line_mult=1.10,
                size_pt=body_size,
                color=BLACK_HEX,
                bold=(idx == 0),
                keep_next=not is_last,
            )
    elif isinstance(opening_note, list):
        for p in opening_note:
            if str(p).strip():
                doc.add_paragraph(
                    str(p).strip(),
                    jc="both",
                    before_pt=0.0,
                    after_pt=6.0,
                    line_mult=1.15,
                    size_pt=body_size,
                    color=BLACK_HEX,
                )

    # Optional Summary of Major Changes Three-Line Table
    summary_tbl = spec.get("summary_of_major_changes") or spec.get("summary_table")
    if isinstance(summary_tbl, dict) and summary_tbl.get("headers"):
        sum_heading = str(
            summary_tbl.get("heading", "Summary of major changes")
        ).strip()
        if sum_heading:
            doc.add_paragraph(
                sum_heading,
                jc="left",
                before_pt=12.0,
                after_pt=6.0,
                line_mult=1.15,
                size_pt=heading_size,
                color=BLACK_HEX,
                bold=True,
                keep_next=True,
            )
        doc.add_table(
            headers=[str(h) for h in summary_tbl["headers"]],
            rows=[[str(c) for c in r] for r in summary_tbl.get("rows", [])],
            caption=summary_tbl.get("caption"),
            note=summary_tbl.get("note"),
            col_widths_pct=summary_tbl.get("col_widths_pct"),
            col_align=summary_tbl.get("col_align"),
            font_size_pt=float(summary_tbl.get("font_size_pt", 9.0)),
            caption_size_pt=body_size,
        )

    # Reviewer / Editor Sections
    sections = spec.get("sections") or spec.get("reviewers") or []
    for sec_idx, sec in enumerate(sections):
        sec_heading = str(
            sec.get("heading", f"Response to Reviewer #{sec_idx + 1}")
        ).strip()
        pb = bool(sec.get("page_break_before", False))
        doc.add_paragraph(
            sec_heading,
            jc="left",
            before_pt=12.0 if not pb else 0.0,
            after_pt=6.0,
            line_mult=1.15,
            size_pt=heading_size,
            color=BLACK_HEX,
            bold=True,
            keep_next=True,
            page_break_before=pb,
        )

        # Optional general reviewer intro comment (10.5 pt Bold Black)
        intro = sec.get("intro")
        if intro:
            intro_list = [intro] if isinstance(intro, str) else list(intro)
            for idx, p in enumerate(intro_list):
                if str(p).strip():
                    doc.add_paragraph(
                        str(p).strip(),
                        jc="both",
                        before_pt=4.0 if idx == 0 else 2.0,
                        after_pt=4.0,
                        line_mult=1.15,
                        size_pt=body_size,
                        color=BLACK_HEX,
                        bold=True,
                        keep_next=(idx == len(intro_list) - 1 and len(str(p).split()) <= 50),
                        parse_markup=False,
                    )

        intro_resp = sec.get("intro_response")
        if intro_resp:
            ir_list = [intro_resp] if isinstance(intro_resp, str) else list(intro_resp)
            for idx, p in enumerate(ir_list):
                txt = str(p).strip()
                if not txt:
                    continue
                if idx == 0:
                    runs = [
                        {
                            "text": "Response: ",
                            "bold": True,
                            "italic": False,
                            "color": blue_hex,
                            "size_pt": body_size,
                        }
                    ] + parse_inline_spans(
                        txt,
                        base_bold=False,
                        base_italic=False,
                        base_color=blue_hex,
                        base_size_pt=body_size,
                    )
                    doc.add_paragraph(
                        runs=runs,
                        jc="both",
                        before_pt=0.0,
                        after_pt=5.0,
                        line_mult=1.15,
                        size_pt=body_size,
                        color=blue_hex,
                    )
                else:
                    doc.add_paragraph(
                        txt,
                        jc="both",
                        before_pt=0.0,
                        after_pt=5.0,
                        line_mult=1.15,
                        size_pt=body_size,
                        color=blue_hex,
                    )

        # Point-by-point comment items
        items = sec.get("comments") or sec.get("items") or []
        for item in items:
            if item.get("sub_heading"):
                doc.add_paragraph(
                    str(item["sub_heading"]).strip(),
                    jc="left",
                    before_pt=8.0,
                    after_pt=4.0,
                    line_mult=1.15,
                    size_pt=body_size,
                    color=BLACK_HEX,
                    bold=True,
                    keep_next=True,
                )

            cid = str(item.get("id") or item.get("label") or "").strip()
            raw_comment = item.get("comment", "")
            comment_paras = (
                [raw_comment] if isinstance(raw_comment, str) else list(raw_comment)
            )
            comment_paras = [str(c).strip() for c in comment_paras if str(c).strip()]

            for c_idx, c_text in enumerate(comment_paras):
                display = (
                    f"{cid}: {c_text}"
                    if (c_idx == 0 and cid and not c_text.startswith(cid))
                    else c_text
                )
                is_final_c = c_idx == len(comment_paras) - 1
                doc.add_paragraph(
                    display,
                    jc="both",
                    before_pt=9.0 if c_idx == 0 else 2.0,
                    after_pt=4.0,
                    line_mult=1.15,
                    size_pt=body_size,
                    color=BLACK_HEX,
                    bold=True,
                    keep_next=(is_final_c and len(display.split()) <= 50),
                    parse_markup=False,
                )

            resp_label = str(item.get("response_label", "Response:")).strip()
            if not resp_label.endswith(":"):
                resp_label += ":"

            raw_resp = item.get("response", [])
            resp_paras = [raw_resp] if isinstance(raw_resp, str) else list(raw_resp)
            resp_paras = [str(r).strip() for r in resp_paras if str(r).strip()]
            label_emitted = False

            for r_idx, r_text in enumerate(resp_paras):
                if r_idx == 0:
                    runs = [
                        {
                            "text": resp_label + " ",
                            "bold": True,
                            "italic": False,
                            "color": blue_hex,
                            "size_pt": body_size,
                        }
                    ] + parse_inline_spans(
                        r_text,
                        base_bold=False,
                        base_italic=False,
                        base_color=blue_hex,
                        base_size_pt=body_size,
                    )
                    doc.add_paragraph(
                        runs=runs,
                        jc="both",
                        before_pt=0.0,
                        after_pt=5.0,
                        line_mult=1.15,
                        size_pt=body_size,
                        color=blue_hex,
                    )
                    label_emitted = True
                else:
                    doc.add_paragraph(
                        r_text,
                        jc="both",
                        before_pt=0.0,
                        after_pt=5.0,
                        line_mult=1.15,
                        size_pt=body_size,
                        color=blue_hex,
                    )

            # Optional ordered mixed blocks (prose / bullet / quote / table / figure)
            for blk in item.get("blocks", []) or []:
                btype = str(blk.get("type", "paragraph")).strip().lower()
                if btype == "paragraph":
                    txt = str(blk.get("text", "")).strip()
                    if not txt:
                        continue
                    if not label_emitted:
                        runs = [
                            {
                                "text": resp_label + " ",
                                "bold": True,
                                "italic": False,
                                "color": blue_hex,
                                "size_pt": body_size,
                            }
                        ] + parse_inline_spans(
                            txt,
                            base_bold=False,
                            base_italic=False,
                            base_color=blue_hex,
                            base_size_pt=body_size,
                        )
                        doc.add_paragraph(
                            runs=runs,
                            jc="both",
                            before_pt=0.0,
                            after_pt=5.0,
                            line_mult=1.15,
                            size_pt=body_size,
                            color=blue_hex,
                        )
                        label_emitted = True
                    else:
                        doc.add_paragraph(
                            txt,
                            jc="both",
                            before_pt=0.0,
                            after_pt=5.0,
                            line_mult=1.15,
                            size_pt=body_size,
                            color=blue_hex,
                        )
                elif btype == "bullet":
                    txt = str(blk.get("text", "")).strip()
                    if txt:
                        if not label_emitted:
                            runs = [
                                {
                                    "text": resp_label + " ",
                                    "bold": True,
                                    "italic": False,
                                    "color": blue_hex,
                                    "size_pt": body_size,
                                }
                            ] + parse_inline_spans(
                                txt,
                                base_bold=False,
                                base_italic=False,
                                base_color=blue_hex,
                                base_size_pt=body_size,
                            )
                            doc.add_paragraph(
                                runs=runs,
                                jc="both",
                                before_pt=0.0,
                                after_pt=4.0,
                                line_mult=1.15,
                                left_pt=18.0,
                                hanging_pt=12.0,
                                size_pt=body_size,
                                color=blue_hex,
                            )
                            label_emitted = True
                        else:
                            doc.add_paragraph(
                                txt,
                                jc="both",
                                before_pt=0.0,
                                after_pt=4.0,
                                line_mult=1.15,
                                left_pt=18.0,
                                hanging_pt=12.0,
                                size_pt=body_size,
                                color=blue_hex,
                            )
                elif btype == "quote":
                    if not label_emitted:
                        doc.add_paragraph(
                            runs=[{"text": resp_label, "bold": True, "italic": False, "color": blue_hex, "size_pt": body_size}],
                            jc="left",
                            before_pt=0.0,
                            after_pt=3.0,
                            line_mult=1.15,
                            size_pt=body_size,
                            color=blue_hex,
                            keep_next=True,
                        )
                        label_emitted = True
                    _render_quote_block(doc, blk, blue_hex, quote_size, body_size)
                elif btype == "table":
                    if not label_emitted:
                        doc.add_paragraph(
                            runs=[{"text": resp_label, "bold": True, "italic": False, "color": blue_hex, "size_pt": body_size}],
                            jc="left",
                            before_pt=0.0,
                            after_pt=3.0,
                            line_mult=1.15,
                            size_pt=body_size,
                            color=blue_hex,
                            keep_next=True,
                        )
                        label_emitted = True
                    doc.add_table(
                        headers=[str(h) for h in blk.get("headers", [])],
                        rows=[[str(c) for c in r] for r in blk.get("rows", [])],
                        caption=blk.get("caption"),
                        note=blk.get("note"),
                        col_widths_pct=blk.get("col_widths_pct"),
                        col_align=blk.get("col_align"),
                        font_size_pt=float(blk.get("font_size_pt", 9.0)),
                        caption_size_pt=body_size,
                    )
                elif btype in ("figure", "image"):
                    if not label_emitted:
                        doc.add_paragraph(
                            runs=[{"text": resp_label, "bold": True, "italic": False, "color": blue_hex, "size_pt": body_size}],
                            jc="left",
                            before_pt=0.0,
                            after_pt=3.0,
                            line_mult=1.15,
                            size_pt=body_size,
                            color=blue_hex,
                            keep_next=True,
                        )
                        label_emitted = True
                    doc.add_figure(
                        image_path_str=str(blk["path"]),
                        caption=blk.get("caption"),
                        width_cm=blk.get("width_cm"),
                        max_height_cm=float(blk.get("max_height_cm", 18.5)),
                        align=str(blk.get("align", "center")),
                        alt_text=blk.get("alt_text"),
                        caption_size_pt=float(blk.get("caption_size_pt", body_size)),
                    )

            # Standard flat quotes / tables / figures / closing
            for q in item.get("quotes") or item.get("quotations") or []:
                _render_quote_block(doc, q, blue_hex, quote_size, body_size)

            for tbl in item.get("tables", []) or []:
                doc.add_table(
                    headers=[str(h) for h in tbl.get("headers", [])],
                    rows=[[str(c) for c in r] for r in tbl.get("rows", [])],
                    caption=tbl.get("caption"),
                    note=tbl.get("note"),
                    col_widths_pct=tbl.get("col_widths_pct"),
                    col_align=tbl.get("col_align"),
                    font_size_pt=float(tbl.get("font_size_pt", 9.0)),
                    caption_size_pt=body_size,
                )

            for fig in item.get("figures") or item.get("images") or []:
                doc.add_figure(
                    image_path_str=str(fig["path"]),
                    caption=fig.get("caption"),
                    width_cm=fig.get("width_cm"),
                    max_height_cm=float(fig.get("max_height_cm", 18.5)),
                    align=str(fig.get("align", "center")),
                    alt_text=fig.get("alt_text"),
                    caption_size_pt=float(fig.get("caption_size_pt", body_size)),
                )

            closing_txt = str(item.get("closing", "")).strip()
            if closing_txt:
                doc.add_paragraph(
                    closing_txt,
                    jc="both",
                    before_pt=0.0,
                    after_pt=5.0,
                    line_mult=1.15,
                    size_pt=body_size,
                    color=blue_hex,
                )

    # Optional document-level closing / sign-off block (10.5 pt Black, left, 8.0 / 3.0 pt)
    doc_closing = str(spec.get("closing_line") or spec.get("sign_off") or "").strip()
    if doc_closing:
        doc.add_paragraph(
            doc_closing,
            jc="left",
            before_pt=8.0,
            after_pt=3.0,
            line_mult=1.15,
            size_pt=body_size,
            color=BLACK_HEX,
            keep_next=bool(spec.get("signature")),
        )
    doc_sig = spec.get("signature")
    if isinstance(doc_sig, list):
        sig_lines = [str(x).strip() for x in doc_sig if str(x).strip()]
        for s_idx, s_line in enumerate(sig_lines):
            doc.add_paragraph(
                s_line,
                jc="left",
                before_pt=0.0,
                after_pt=0.0 if s_idx == len(sig_lines) - 1 else 1.0,
                line_mult=1.10,
                size_pt=body_size,
                color=BLACK_HEX,
                bold=(s_idx == 0),
                keep_next=(s_idx < len(sig_lines) - 1),
            )

    doc.write(output_path)


# ---------------------------------------------------------------------------
# Input Spec Loader (JSON or Markdown-Frontmatter / Fenced JSON)
# ---------------------------------------------------------------------------

def _parse_simple_yaml_frontmatter(yaml_text: str) -> dict[str, Any]:
    data: dict[str, Any] = {}
    current_list_key: str | None = None
    for raw_line in yaml_text.splitlines():
        line = raw_line.rstrip()
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        m_list = re.match(r"^\s*-\s+(.*)$", line)
        if m_list and current_list_key is not None:
            val = m_list.group(1).strip().strip('"').strip("'")
            data[current_list_key].append(val)
            continue
        m_kv = re.match(r"^([A-Za-z0-9_\-]+)\s*:\s*(.*)$", line)
        if m_kv:
            key = m_kv.group(1).strip().replace("-", "_")
            val = m_kv.group(2).strip()
            if not val:
                data[key] = []
                current_list_key = key
            else:
                current_list_key = None
                if val.startswith("[") and val.endswith("]"):
                    try:
                        data[key] = json.loads(val)
                    except json.JSONDecodeError:
                        data[key] = [
                            v.strip().strip('"').strip("'")
                            for v in val[1:-1].split(",")
                            if v.strip()
                        ]
                elif val.lower() in ("true", "false"):
                    data[key] = val.lower() == "true"
                else:
                    data[key] = val.strip('"').strip("'")
    return data


def load_spec(input_path: Path) -> dict[str, Any]:
    raw = input_path.read_text(encoding="utf-8")
    if input_path.suffix.lower() == ".json":
        obj = json.loads(raw)
        if not isinstance(obj, dict):
            raise ValueError("Top-level JSON spec must be a JSON object.")
        return obj

    m_json = re.search(r"```json\s*\n(.*?)\n```", raw, flags=re.S)
    if m_json:
        obj = json.loads(m_json.group(1))
        if isinstance(obj, dict):
            return obj

    meta: dict[str, Any] = {}
    body = raw
    m_fm = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)$", raw, flags=re.S)
    if m_fm:
        meta = _parse_simple_yaml_frontmatter(m_fm.group(1))
        body = m_fm.group(2)

    paras = [p.strip() for p in re.split(r"\n\s*\n", body.strip()) if p.strip()]
    if "paragraphs" not in meta and "body_paragraphs" not in meta and paras:
        meta["body_paragraphs"] = paras
    return meta


# ---------------------------------------------------------------------------
# Schema Printer (--print-schema)
# ---------------------------------------------------------------------------

SCHEMAS: dict[str, dict[str, Any]] = {
    "initial_cover_letter": {
        "mode": "initial_cover_letter",
        "paper": "a4",
        "margins": "wide_sides",
        "font_size_pt": 11.0,
        "metadata": {
            "author": "Lin Wei",
            "title": "Initial Submission Cover Letter",
        },
        "date": "14 October 2026",
        "recipient": {
            "name": "Prof. Henrik Lindholm",
            "role": "Editor-in-Chief",
            "journal": "Journal of Applied Ecosystem Biogeochemistry",
        },
        "salutation": "Dear Prof. Lindholm,",
        "opening": (
            'We wish to submit our Research Article, titled "Subsoil root turnover '
            'accounts for nearly half of annual organic carbon inputs in temperate '
            'grasslands," for consideration for publication in *Journal of Applied '
            'Ecosystem Biogeochemistry*. The manuscript is co-authored by Lin Wei, '
            "Marta Alvarez, and David Okafor."
        ),
        "body_paragraphs": [
            "Paragraph 4A: State the concrete scientific problem, prior limitation, study scale, and analytical design.",
            "Paragraph 4B: Report 1–3 verified, unit-bearing quantitative findings and bounded scientific advance.",
            "Paragraph 4C: Explain specific fit to *Journal of Applied Ecosystem Biogeochemistry* topics and readers.",
        ],
        "declarations": (
            "This manuscript is original, has not been published elsewhere, and is not "
            "under consideration by another journal. All authors have reviewed and "
            "approved the final version and agree to its submission to *Journal of "
            "Applied Ecosystem Biogeochemistry*. The authors declare no competing "
            "financial or non-financial interests."
        ),
        "closing": "Thank you for considering our manuscript for publication. We look forward to your editorial decision.",
        "sign_off": "Sincerely,",
        "signature": {
            "name": "Lin Wei",
            "title": "Ph.D.",
            "corresponding": True,
            "affiliation": "Department of Earth System Science, Horizon University",
            "address": "120 Meridian Avenue, Northbridge, NB 40210, Canada",
            "email": "l.wei@horizon-univ.example",
            "tel": "+1-555-019-4821",
        },
    },
    "revision_cover_letter": {
        "mode": "revision_cover_letter",
        "paper": "a4",
        "margins": "wide_sides",
        "font_size_pt": 12.0,
        "metadata": {
            "author": "Lin Wei",
            "title": "Revision Cover Letter",
        },
        "date": "18 November 2026",
        "manuscript_id": "JAEB-D-26-01482",
        "manuscript_title": "Subsoil root turnover accounts for nearly half of annual organic carbon inputs in temperate grasslands",
        "journal": "Journal of Applied Ecosystem Biogeochemistry",
        "salutation": "Dear Prof. Lindholm,",
        "opening": (
            "Thank you for handling our manuscript and coordinating the peer-review "
            "evaluation. We submit the revised manuscript along with a point-by-point "
            "response to all reviewer comments."
        ),
        "major_changes": [
            {
                "label": "Depth-resolved uncertainty bounds",
                "detail": "Added site-clustered bootstrap 95% confidence intervals across all depth intervals in Methods and Results.",
            },
            {
                "label": "Scope delimitation",
                "detail": "Bounded empirical inference strictly to temperate mineral-soil grasslands with 0–100 cm sampling records.",
            },
        ],
        "package_files": [
            "revised manuscript (clean)",
            "revised manuscript (tracked changes)",
            "point-by-point response to reviewers",
            "revised figures and supplementary tables",
        ],
        "closing": (
            "All revisions are coordinated across the manuscript, figures, and "
            "supplementary material. We respectfully request reconsideration for "
            "publication in *Journal of Applied Ecosystem Biogeochemistry*."
        ),
        "sign_off": "Yours sincerely,",
        "signature": {
            "name": "Lin Wei",
            "on_behalf": "On behalf of all authors",
            "affiliation": "Department of Earth System Science, Horizon University",
            "address": "120 Meridian Avenue, Northbridge, NB 40210, Canada",
            "email": "l.wei@horizon-univ.example",
        },
    },
    "response_to_reviewers": {
        "mode": "response_to_reviewers",
        "paper": "a4",
        "margins": "wide_sides",
        "blue_theme": "modern",
        "quote_size_pt": 9.0,
        "metadata": {
            "author": "Lin Wei",
            "title": "Point-by-Point Response to Reviewers",
        },
        "title": "Point-by-Point Response to Reviewers",
        "manuscript_id": "JAEB-D-26-01482",
        "manuscript_title": "Subsoil root turnover accounts for nearly half of annual organic carbon inputs in temperate grasslands",
        "journal": "Journal of Applied Ecosystem Biogeochemistry",
        "revision_round": "Major Revision (Round 1)",
        "summary_of_major_changes": {
            "heading": "Summary of major changes",
            "caption": "Table R1. Overview of principal manuscript revisions and verified locations.",
            "headers": ["Theme", "Summary of revision", "Manuscript location"],
            "rows": [
                ["Uncertainty quantification", "Added site-clustered bootstrap 95% CIs for 30–100 cm inputs.", "Section 2.4, Lines 188–204"],
                ["Scope boundary", "Restricted interpretation to temperate mineral-soil grasslands.", "Section 4.3, Lines 412–425"],
            ],
            "col_widths_pct": [24, 52, 24],
        },
        "sections": [
            {
                "heading": "Response to Reviewer #1",
                "page_break_before": False,
                "comments": [
                    {
                        "id": "Comment 1.1",
                        "comment": "Please report confidence intervals for subsoil carbon inputs and explain how site-level clustering was handled.",
                        "response": [
                            "We agree that site-clustered uncertainty bounds strengthen the subsoil estimates. We computed 1,000-iteration block-bootstrap 95% confidence intervals resampled at the site level (n = 42 sites) and added the exact procedure and intervals to Methods and Results.",
                        ],
                        "quotes": [
                            {
                                "location": "Revised manuscript, Section 2.4, Lines 188–196",
                                "text": "To account for within-site spatial dependence, we estimated 95% confidence intervals for annual fine-root carbon input using 1,000 site-clustered bootstrap replicates across all 42 grassland sites.",
                            }
                        ],
                        "tables": [
                            {
                                "caption": "Table R2. Depth-resolved annual fine-root carbon inputs with site-clustered 95% confidence intervals.",
                                "headers": ["Depth interval", "Mean input (g C m^{-2} yr^{-1})", "95% CI (g C m^{-2} yr^{-1})"],
                                "rows": [
                                    ["0–30 cm", "178", "156–201"],
                                    ["30–100 cm", "140", "114–168"],
                                ],
                                "col_widths_pct": [30, 35, 35],
                            }
                        ],
                        "figures": [
                            {
                                "path": "path/to/revised_figure_r1.png",
                                "caption": "Figure R1. Depth distribution of fine-root carbon inputs across 42 temperate grassland sites.",
                                "width_cm": 13.5,
                                "align": "center",
                            }
                        ],
                        "closing": "These additions make the site-level uncertainty structure explicit across both topsoil and subsoil layers.",
                    }
                ],
            }
        ],
    },
}


# ---------------------------------------------------------------------------
# Unified Build Entrypoint & CLI
# ---------------------------------------------------------------------------

def build_docx_from_spec(
    spec: dict[str, Any],
    output_path: Path,
    *,
    mode_override: str | None = None,
    paper_override: str | None = None,
    blue_theme_override: str | None = None,
    quote_size_override: float | None = None,
    base_dir: Path | None = None,
) -> str:
    raw_mode = mode_override or str(spec.get("mode", ""))
    if not raw_mode:
        raise ValueError(
            "Document mode must be specified in spec['mode'] or via --mode."
        )
    mode = normalize_mode(raw_mode)

    if mode == "initial_cover_letter":
        build_initial_cover_letter(
            spec, output_path, paper_override=paper_override, base_dir=base_dir
        )
    elif mode == "revision_cover_letter":
        build_revision_cover_letter(
            spec, output_path, paper_override=paper_override, base_dir=base_dir
        )
    elif mode == "response_to_reviewers":
        build_response_to_reviewers(
            spec,
            output_path,
            paper_override=paper_override,
            blue_theme_override=blue_theme_override,
            quote_size_override=quote_size_override,
            base_dir=base_dir,
        )
    return mode


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Build Microsoft-Word-clean academic correspondence .docx files "
            "(zero third-party dependencies)."
        )
    )
    parser.add_argument(
        "positional_input",
        nargs="?",
        help="Input JSON or Markdown spec file (optional if --input is used).",
    )
    parser.add_argument(
        "positional_output",
        nargs="?",
        help="Output .docx path (optional if -o/--output is used).",
    )
    parser.add_argument("--input", "-i", dest="input_file", help="Input JSON or Markdown spec file.")
    parser.add_argument("--output", "-o", dest="output_file", help="Output .docx file path.")
    parser.add_argument(
        "--mode",
        help="Override document mode: initial_cover_letter | revision_cover_letter | response_to_reviewers.",
    )
    parser.add_argument(
        "--paper",
        choices=["a4", "letter", "letter_compact"],
        help="Override paper size/profile: a4 (default), letter, or letter_compact.",
    )
    parser.add_argument(
        "--blue-theme",
        choices=["modern", "classic"],
        help="Override response blue theme: modern (#002FFE, default) or classic (#0070C0).",
    )
    parser.add_argument(
        "--quote-size",
        type=float,
        help="Override verbatim quote block font size in pt (default: 9.0; 9.5 also supported).",
    )
    parser.add_argument(
        "--print-schema",
        metavar="MODE",
        help="Print example JSON schema for initial_cover_letter | revision_cover_letter | response_to_reviewers | all and exit.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)

    if args.print_schema:
        key = args.print_schema.strip().lower().replace("-", "_")
        if key == "all":
            print(json.dumps(SCHEMAS, indent=2, ensure_ascii=False))
            return 0
        mode = normalize_mode(key)
        print(json.dumps(SCHEMAS[mode], indent=2, ensure_ascii=False))
        return 0

    in_str = args.input_file or args.positional_input
    out_str = args.output_file or args.positional_output
    if not in_str or not out_str:
        print(
            "Error: Provide input spec and output .docx path (or use --print-schema <mode>).",
            file=sys.stderr,
        )
        return 2

    input_path = Path(in_str).resolve()
    output_path = Path(out_str).resolve()
    spec = load_spec(input_path)
    mode = build_docx_from_spec(
        spec,
        output_path,
        mode_override=args.mode,
        paper_override=args.paper,
        blue_theme_override=args.blue_theme,
        quote_size_override=args.quote_size,
        base_dir=input_path.parent,
    )
    print(f"BUILT [{mode}]: {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
