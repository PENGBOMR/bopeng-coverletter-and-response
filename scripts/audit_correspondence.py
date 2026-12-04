#!/usr/bin/env python3
"""Zero-dependency OOXML & Editorial Stance Auditor for Academic Correspondence.

Pure Python 3.10+ standard library only (no third-party dependencies).
Audits .docx, .md, and .txt files across three correspondence modes:
  - initial_cover_letter
  - revision_cover_letter
  - response_to_reviewers

Performs BOTH:
  1. Hard OOXML Typography & Hygiene Verification (.docx):
     - Core 6 OOXML package parts well-formed (XML-01)
     - Track changes OFF (<w:trackRevisions> absent), 0 <w:ins>/<w:del>, 0 comments (XML-02/03)
     - 100% Times New Roman font purity across runs & styles (FONT-01/02)
     - Zero residual highlights (<w:highlight>, even on whitespace runs) (HL-01)
     - Zero non-white paragraph/run shading fills (SHD-01, catches #EFEFEF)
     - Zero repeated consecutive blank spacer paragraphs (BLANK-01/02)
     - Portrait A4/Letter geometry, margins, and mode-specific font size checks (PAGE-01/02, SIZE-01)
     - Response color-coding compliance (#000000 bold comments, #002FFE modern or
       #0070C0 classic blue responses, blue italic verbatim manuscript quotations,
       zero unapproved stray colors, never mixing blue themes) (COLOR-01/02)
     - Three-line table compliance (1.0 pt top/bottom, 0.75 pt header divider,
       zero vertical rules, zero internal body rules, zero cell shading) (TBL-01..04)
     - Embedded media/relationship integrity, unique docPr IDs, width cap, and
       PNG/JPG pixel aspect-ratio verification (IMG-01)
  2. Editorial Content, Calibrated Stance, Structure & Privacy Hygiene (.docx/.md/.txt):
     - Word-count budgets & 1-page fit check (BUDGET-01)
     - Mandatory structural elements per mode & dangling attachment check (STRUCT-01)
     - Banned groveling/apology & flattery spam (STANCE-01/02)
     - Banned AI hype & inflated prose (STANCE-03)
     - Banned non-scientific pushback excuses (time/funding/budget) (STANCE-04)
     - Banned hostile rebukes & hollow one-line compliance replies (STANCE-05)
     - Cross-reviewer leakage check (--isolated-reviewer) (ISO-01)
     - Banned English contractions (HYG-01)
     - Banned internal codes & underscore identifier strings (HYG-02)
     - Unresolved template placeholders (HYG-03)
     - ASCII hyphen in numeric/line ranges & CJK/full-width leaks (HYG-04)
     - Local filesystem path leaks (PRIV-01)
"""

from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import asdict, dataclass
import json
from pathlib import Path
import re
import struct
import sys
from typing import Any
import xml.etree.ElementTree as ET
import zipfile

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

# ---------------------------------------------------------------------------
# Constants & XML Namespaces
# ---------------------------------------------------------------------------

W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
W = f"{{{W_NS}}}"
R_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
R = f"{{{R_NS}}}"
WP_NS = "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
WP = f"{{{WP_NS}}}"
A_NS = "http://schemas.openxmlformats.org/drawingml/2006/main"
A = f"{{{A_NS}}}"
REL_NS = "http://schemas.openxmlformats.org/package/2006/relationships"
REL = f"{{{REL_NS}}}"
CT_NS = "http://schemas.openxmlformats.org/package/2006/content-types"
CT = f"{{{CT_NS}}}"

TARGET_FONT = "Times New Roman"
BLUE_THEMES = {
    "modern": {"002FFE"},
    "classic": {"0070C0"},
    "any": {"002FFE", "0070C0"},
}

CORE_OOXML_PARTS = (
    "[Content_Types].xml",
    "_rels/.rels",
    "word/document.xml",
    "word/styles.xml",
    "word/settings.xml",
    "word/_rels/document.xml.rels",
)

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


@dataclass
class Finding:
    severity: str  # "FAIL" or "WARN"
    code: str
    category: str
    message: str
    evidence: str = ""


# ---------------------------------------------------------------------------
# Pure-Stdlib Image Dimension Reader (PNG & JPEG for IMG-01 Aspect Check)
# ---------------------------------------------------------------------------

def _read_image_dims_from_bytes(data: bytes) -> tuple[int, int] | None:
    if len(data) < 24:
        return None
    if data[:8] == b"\x89PNG\r\n\x1a\n" and data[12:16] == b"IHDR":
        w, h = struct.unpack(">II", data[16:24])
        return (int(w), int(h)) if w > 0 and h > 0 else None
    if data[:2] == b"\xff\xd8":
        pos = 2
        n = len(data)
        sof = {0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF}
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
            if marker in sof and pos + 7 <= n:
                h, w = struct.unpack(">HH", data[pos + 3 : pos + 7])
                return (int(w), int(h)) if w > 0 and h > 0 else None
            pos += seg_len
    return None


# ---------------------------------------------------------------------------
# Compiled Text Audit Patterns
# ---------------------------------------------------------------------------

URL_RE = re.compile(r"https?://\S+", re.I)
EMAIL_RE = re.compile(r"\b[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}\b")
DOI_RE = re.compile(r"\b10\.\d{4,9}/\S+")
ORCID_RE = re.compile(r"\b\d{4}-\d{4}-\d{4}-\d{3}[0-9X]\b")
PHONE_RE = re.compile(r"(?:\+\d{1,3}[- ]?)?\b\d{2,4}-\d{3,4}(?:-\d{3,5})+\b")
MS_ID_RE = re.compile(r"\b[A-Z]{2,}(?:-[A-Z0-9]{1,5})?-\d{2,4}-\d{3,}\b")
STACKED_HEDGE_RE = re.compile(
    r"\b(?:may\s+potentially|might\s+possibly|could\s+perhaps|might\s+potentially|could\s+possibly|may\s+possibly|perhaps\s+might)\b",
    re.I,
)
EM_DASH_RE = re.compile(r"—")
POINT_TO_POINT_TYPO_RE = re.compile(r"\bpoint-to-point\b", re.I)
TEL_NO_SPACE_RE = re.compile(r"\bTel:\S")

APOLOGY_RE = re.compile(
    r"\b(?:"
    r"(?:sincerely\s+|deeply\s+|truly\s+)?apologiz(?:e|es|ed|ing)|"
    r"apologies\s+(?:for|to)|"
    r"(?:deeply\s+|truly\s+|very\s+)?sorry|"
    r"regrettably|"
    r"we\s+regret\s+(?:our|the|this|that)|"
    r"embarrassing\s+(?:mistake|oversight|error)|"
    r"careless\s+(?:mistake|error)|"
    r"we\s+humbly|"
    r"fatal\s+flaw"
    r")\b",
    re.I,
)

HARD_FLATTERY_RE = re.compile(
    r"\b(?:"
    r"(?:prestigious|esteemed|renowned|top-tier|high-impact)\s+journal|"
    r"timely\s+and\s+exciting"
    r")\b",
    re.I,
)

SPAM_FLATTERY_RE = re.compile(
    r"\b(?:"
    r"(?:greatly|tremendously|enormously|vastly)\s+(?:improved|strengthened|enhanced)|"
    r"(?:very\s+|extremely\s+|highly\s+)?insightful\s+(?:comment|suggestion|point|feedback)s?|"
    r"(?:brilliant|invaluable|extraordinary|wonderful|fantastic)\s+(?:comment|suggestion|point|feedback)s?|"
    r"(?:deeply|eternally|immensely)\s+grateful"
    r")\b",
    re.I,
)

AI_HYPE_RE = re.compile(
    r"\b(?:"
    r"fill(?:s|ed|ing)?\s+(?:the|a|this)\s+(?:critical\s+|major\s+|important\s+|key\s+)?gap|"
    r"major\s+knowledge\s+gap|"
    r"groundbreaking|"
    r"paradigm\s+shift|novel\s+paradigm|"
    r"unprecedented|"
    r"game-changing|"
    r"revolutionary|"
    r"transformative|"
    r"landmark\s+(?:study|paper|work)|"
    r"seminal\s+(?:study|paper|work|contribution)|"
    r"first\s+study|"
    r"first[\s-]ever|"
    r"for\s+the\s+first\s+time|"
    r"delve|tapestry|linchpin|cornerstone|plethora|myriad|"
    r"elucidate|unravel|decipher|underscore|showcase|utilize|whilst|whereby|inasmuch\s+as"
    r")\b",
    re.I,
)

NON_SCIENTIFIC_EXCUSE_RE = re.compile(
    r"\b(?:"
    r"limited\s+(?:time|funding|budget|resources)|"
    r"lack\s+of\s+(?:funding|budget|time|money|resources)|"
    r"out\s+of\s+budget|"
    r"beyond\s+our\s+(?:budget|funding|capacity)|"
    r"too\s+(?:expensive|costly|time[\s-]consuming)|"
    r"(?:time|funding|budget)\s+constraints?|"
    r"tight\s+deadline|"
    r"graduation\s+(?:deadline|timeline|requirement)"
    r")\b",
    re.I,
)

HOSTILE_REBUKE_RE = re.compile(
    r"\b(?:"
    r"the\s+reviewer\s+(?:is\s+wrong|misunderstood|missed|failed\s+to\s+read)|"
    r"as\s+clearly\s+(?:stated|described|explained)\s+in\s+(?:the\s+|our\s+)?original|"
    r"this\s+was\s+already\s+(?:stated|explained|described)\s+in|"
    r"completely\s+unnecessary\s+and\s+irrelevant"
    r")\b",
    re.I,
)

HOLLOW_REPLY_RE = re.compile(
    r"^\s*Response\s*:\s*(?:we\s+agree\.?\s*)?(?:done|revised|fixed|corrected|addressed|agreed|revised\s+accordingly|updated\s+accordingly|we\s+have\s+revised\s+accordingly)\.?\s*$",
    re.I | re.M,
)

CONTRACTIONS_RE = re.compile(
    r"\b(?:"
    r"don|doesn|didn|can|couldn|won|wouldn|shouldn|isn|aren|wasn|weren|haven|hasn|hadn"
    r")['’]t\b"
    r"|\b(?:it|that|there|here|what|who|let)['’]s\b"
    r"|\b(?:we|they|you)['’](?:re|ve|ll|d)\b"
    r"|\bI['’](?:m|ve|ll|d)\b",
    re.I,
)

UNDERSCORE_TOKEN_RE = re.compile(
    r"(?<![A-Za-z0-9_])[A-Za-z][A-Za-z0-9]*(?:_[A-Za-z0-9]+)+(?![A-Za-z0-9_])"
)

INTERNAL_CODE_RE = re.compile(
    r"(?<![A-Za-z0-9_])(?:"
    r"(?:Option|Track|Gate|Scheme|Variant|Config|Setup|Submodel|Model|Scenario|Pipeline)\s*[-]?\s*(?:[A-Z](?![a-z])\d{0,2}|\d{1,2}[A-Za-z]?)"
    r"|Case\s*[-]?\s*[A-Z]\d{1,2}[a-z]?"
    r"|Run\s*[-]?\s*\d{1,2}[A-Za-z]?"
    r"|M\d+(?:/M\d+)+"
    r"|M[0-9](?![A-Za-z0-9])"
    r"|Sol\d+"
    r"|P0\d{2,}"
    r"|v0\d+(?!\.\d)"
    r"|v\d{2,}(?!\.\d)"
    r")(?![A-Za-z0-9_])"
)

CAMEL_CODE_RE = re.compile(
    r"(?<![A-Za-z0-9_])(?:"
    r"[A-Z][a-z]{2,}[A-Z][a-z]{1,}[A-Za-z0-9]*"
    r"|[a-z]{2,}[A-Z][a-z]{2,}[A-Za-z0-9]*"
    r"|[A-Z][a-z]{2,}[A-Z](?![a-z])\d*"
    r")(?![A-Za-z0-9_])"
)

ALLOWED_CAMEL_WORDS = {
    "ArcGIS", "PowerPoint", "GitHub", "GitLab", "LaTeX", "BibTeX",
    "NetCDF", "GeoTIFF", "WorldClim", "BioClim", "TerraClimate", "DayMet",
    "arXiv", "bioRxiv", "medRxiv", "EarthArXiv", "BioRxiv", "MedRxiv",
    "ChemRxiv", "EcoEvoRxiv", "SocArXiv", "PsyArXiv", "ResearchSquare",
    "EndNote", "NoteExpress", "SciPy", "NumPy", "PyTorch",
    "TensorFlow", "LightGBM", "CatBoost", "XGBoost", "RandomForest",
    "OpenStreetMap", "EarthEngine", "GoogleEarth", "JavaScript", "TypeScript",
    "PostgreSQL", "MySQL", "SQLite", "FluxNet", "AmeriFlux", "EuroFlux",
    "ChinaFlux", "BioScience", "GeoHealth", "OneEarth", "SciData",
    "NatCommun", "GlobalChange", "DeVries", "VanDer", "DataCite", "CrossRef",
    "PubMed", "ScienceDirect", "ResearchGate",
}

PLACEHOLDER_RE = re.compile(
    r"\b(?:TBD|TODO|FIXME|XXXX)\b"
    r"|(?<![IVX])XXX(?![IVX])"
    r"|_{3,}"
    r"|\[(?:VERIFY|INSERT|AUTHOR|DATE|TITLE|JOURNAL|MANUSCRIPT|LINE|NAME|EMAIL|AFFILIATION|TODO|PLACEHOLDER|EXACT)[^\]]*\]"
    r"|<(?:\s*)(?:TITLE|AUTHOR|DATE|INSERT|JOURNAL|NAME|EMAIL|MANUSCRIPT)[^>]*>",
    re.I,
)

CROSS_REVIEWER_PHRASE_RE = re.compile(
    r"\b(?:"
    r"(?:the\s+)?other\s+(?:reviewer|referee)s?|"
    r"another\s+(?:reviewer|referee)|"
    r"both\s+(?:reviewers|referees)|"
    r"all\s+(?:reviewers|referees)|"
    r"see\s+(?:our\s+)?response\s+to\s+(?:reviewer|referee)\s*#?\d*|"
    r"as\s+(?:reviewer|referee)\s*#?\d+\s+also"
    r")\b",
    re.I,
)
REVIEWER_NUM_RE = re.compile(r"\b(?:Reviewer|Referee)\s*#?\s*(\d+)\b", re.I)
REVIEWER_CODE_RE = re.compile(r"\bR(\d+)[.\-]\d+\b")
ORDINAL_REVIEWER_RE = re.compile(
    r"\b(first|second|third|fourth)\s+(?:reviewer|referee)\b", re.I
)
ORDINAL_MAP = {"first": 1, "second": 2, "third": 3, "fourth": 4}

RANGE_HYPHEN_LABEL_RE = re.compile(
    r"\b(?:Lines?|pp\.|pages?|Sections?|Tables?|Figs?(?:ures?)?\.?)\s+S?\d+(?:\.\d+)?-S?\d+(?:\.\d+)?\b",
    re.I,
)
RANGE_HYPHEN_UNIT_RE = re.compile(
    r"\b\d+(?:\.\d+)?-\d+(?:\.\d+)?\s*(?:cm|mm|m|km|days?|yr|years?|%|°C|g|kg|Mg|Tg|Pg)\b"
)

CJK_LEAK_RE = re.compile(r"[\u4e00-\u9fff\u3001\u3002\uff0c\uff1a\uff1b\uff08\uff09\u300a\u300b]")
LOCAL_PATH_RE = re.compile(
    r"(?:[A-Za-z]:\\(?:Users|Windows|Program Files|Desktop|Documents|Downloads|home)[^\s\"']*|"
    r"[A-Za-z]:\\[A-Za-z0-9._\-]+\\[A-Za-z0-9._\-\\]+|"
    r"/(?:Users|home)/[A-Za-z0-9._\-]+/[^\s\"']*)",
    re.I,
)


# ---------------------------------------------------------------------------
# OOXML Inspection Helpers
# ---------------------------------------------------------------------------

def _w_attr(el: ET.Element | None, name: str) -> str | None:
    if el is None:
        return None
    return el.attrib.get(f"{W}{name}")


def _load_xml_checked(
    zf: zipfile.ZipFile, name: str, findings: list[Finding], required: bool = False
) -> ET.Element | None:
    if name not in zf.namelist():
        if required:
            findings.append(
                Finding("FAIL", "ooxml_missing_part", "ooxml", f"Missing required OOXML part '{name}'.")
            )
        return None
    try:
        return ET.fromstring(zf.read(name))
    except ET.ParseError as exc:
        findings.append(
            Finding("FAIL", "ooxml_malformed_xml", "ooxml", f"Malformed XML in '{name}': {exc}.")
        )
        return None


def _parse_rpr(rpr: ET.Element | None) -> dict[str, Any]:
    out: dict[str, Any] = {}
    if rpr is None:
        return out
    rf = rpr.find(f"{W}rFonts")
    if rf is not None:
        for k in ("ascii", "hAnsi", "eastAsia", "cs"):
            v = _w_attr(rf, k)
            if v:
                out[f"font_{k}"] = v
    sz = rpr.find(f"{W}sz")
    if sz is not None and _w_attr(sz, "val"):
        try:
            out["size_pt"] = int(_w_attr(sz, "val") or "0") / 2.0
        except ValueError:
            pass
    col = rpr.find(f"{W}color")
    if col is not None and _w_attr(col, "val"):
        out["color"] = (_w_attr(col, "val") or "").upper()
    hl = rpr.find(f"{W}highlight")
    if hl is not None and _w_attr(hl, "val"):
        out["highlight"] = (_w_attr(hl, "val") or "").lower()
    shd = rpr.find(f"{W}shd")
    if shd is not None and _w_attr(shd, "fill"):
        fill = (_w_attr(shd, "fill") or "").upper()
        if fill not in ("AUTO", "FFFFFF", ""):
            out["shading"] = fill
    b = rpr.find(f"{W}b")
    if b is not None:
        out["bold"] = (_w_attr(b, "val") or "1").lower() not in ("0", "false", "off")
    i = rpr.find(f"{W}i")
    if i is not None:
        out["italic"] = (_w_attr(i, "val") or "1").lower() not in ("0", "false", "off")
    return out


def _parse_styles(
    styles_xml: ET.Element | None,
) -> tuple[dict[str, Any], dict[str, dict[str, Any]], str | None]:
    def_rpr: dict[str, Any] = {}
    styles: dict[str, dict[str, Any]] = {}
    default_para_style: str | None = None
    if styles_xml is None:
        return def_rpr, styles, default_para_style

    dd = styles_xml.find(f"{W}docDefaults")
    if dd is not None:
        def_rpr = _parse_rpr(dd.find(f"{W}rPrDefault/{W}rPr"))

    for st in styles_xml.findall(f"{W}style"):
        sid = _w_attr(st, "styleId")
        if not sid:
            continue
        stype = _w_attr(st, "type") or ""
        is_def = _w_attr(st, "default") == "1"
        if stype == "paragraph" and is_def:
            default_para_style = sid
        based = st.find(f"{W}basedOn")
        styles[sid] = {
            "type": stype,
            "basedOn": _w_attr(based, "val"),
            "rpr": _parse_rpr(st.find(f"{W}rPr")),
        }
    return def_rpr, styles, default_para_style


def _resolve_style_rpr(
    sid: str | None,
    styles: dict[str, dict[str, Any]],
    def_rpr: dict[str, Any],
    default_para_style: str | None,
) -> dict[str, Any]:
    cur = sid or default_para_style
    chain: list[dict[str, Any]] = []
    seen: set[str] = set()
    while cur and cur in styles and cur not in seen:
        seen.add(cur)
        chain.append(styles[cur]["rpr"])
        cur = styles[cur].get("basedOn")
    eff = dict(def_rpr)
    for rpr in reversed(chain):
        eff.update(rpr)
    return eff


def _border_info(bdr_el: ET.Element | None) -> dict[str, Any] | None:
    if bdr_el is None:
        return None
    val = (_w_attr(bdr_el, "val") or "").lower()
    if not val or val in ("none", "nil"):
        return None
    try:
        sz = int(_w_attr(bdr_el, "sz") or "0")
    except ValueError:
        sz = 0
    return {
        "val": val,
        "sz": sz,
        "sz_pt": sz / 8.0,
        "color": (_w_attr(bdr_el, "color") or "auto").upper(),
    }


def _extract_run_text(r_el: ET.Element) -> str:
    parts: list[str] = []
    for child in r_el:
        if child.tag == f"{W}t" and child.text:
            parts.append(child.text)
        elif child.tag == f"{W}tab":
            parts.append("\t")
        elif child.tag == f"{W}br":
            parts.append("\n")
    return "".join(parts)


def _has_non_text_content(p_el: ET.Element) -> bool:
    for tag in ("drawing", "pict", "object"):
        if p_el.find(f".//{W}{tag}") is not None:
            return True
    for br in p_el.findall(f".//{W}br"):
        if (_w_attr(br, "type") or "").lower() == "page":
            return True
    return False


# ---------------------------------------------------------------------------
# DOCX OOXML Auditor & Text Extractor
# ---------------------------------------------------------------------------

def _inspect_docx(
    docx_path: Path,
    mode: str,
    blue_theme: str,
    findings: list[Finding],
) -> dict[str, Any]:
    with zipfile.ZipFile(docx_path, "r") as zf:
        names = set(zf.namelist())
        parsed_core = {
            part: _load_xml_checked(zf, part, findings, required=True)
            for part in CORE_OOXML_PARTS
        }
        doc_xml = parsed_core["word/document.xml"]
        styles_xml = parsed_core["word/styles.xml"]
        settings_xml = parsed_core["word/settings.xml"]
        doc_rels_xml = parsed_core["word/_rels/document.xml.rels"]
        ct_xml = parsed_core["[Content_Types].xml"]
        comments_xml = _load_xml_checked(zf, "word/comments.xml", findings, required=False)

        media_bytes: dict[str, bytes] = {
            n: zf.read(n) for n in names if n.startswith("word/media/")
        }

    if doc_xml is None:
        return {"all_text": "", "author_text": "", "headings": [], "metrics": {}}

    def_rpr, styles, default_para_style = _parse_styles(styles_xml)
    body = doc_xml.find(f"{W}body")
    if body is None:
        findings.append(
            Finding("FAIL", "ooxml_missing_body", "ooxml", "Missing <w:body> in word/document.xml.")
        )
        return {"all_text": "", "author_text": "", "headings": [], "metrics": {}}

    # 1. Track changes ON / residual revisions / comments (XML-02, XML-03)
    if settings_xml is not None:
        tr = settings_xml.find(f"{W}trackRevisions")
        if tr is not None:
            val = (_w_attr(tr, "val") or "1").lower()
            if val not in ("0", "false", "off"):
                findings.append(
                    Finding(
                        "FAIL",
                        "ooxml_track_revisions_on",
                        "ooxml",
                        "Track Changes is enabled (<w:trackRevisions>) in word/settings.xml; final correspondence must have tracking OFF.",
                    )
                )

    rev_tags = ["ins", "del", "moveFrom", "moveTo"]
    rev_counts = {t: len(doc_xml.findall(f".//{W}{t}")) for t in rev_tags}
    if sum(rev_counts.values()) > 0:
        findings.append(
            Finding(
                "FAIL",
                "ooxml_residual_revisions",
                "ooxml",
                f"Residual tracked revision elements found in document.xml: {rev_counts}.",
            )
        )

    comment_count = 0
    if comments_xml is not None:
        comment_count = len(comments_xml.findall(f"{W}comment"))
    comment_refs = len(doc_xml.findall(f".//{W}commentReference")) + len(
        doc_xml.findall(f".//{W}commentRangeStart")
    )
    if comment_count > 0 or comment_refs > 0:
        findings.append(
            Finding(
                "FAIL",
                "ooxml_residual_comments",
                "ooxml",
                f"Residual Word comments found (comments={comment_count}, anchors={comment_refs}); strip all comments before delivery.",
            )
        )

    # 2. Check docDefaults & Normal style font purity (FONT-02)
    bad_style_fonts: set[str] = set()
    for slot in ("font_ascii", "font_hAnsi", "font_cs", "font_eastAsia"):
        fval = def_rpr.get(slot)
        if fval and fval != TARGET_FONT:
            bad_style_fonts.add(f"docDefaults.{slot}={fval}")
    if default_para_style and default_para_style in styles:
        nrpr = styles[default_para_style]["rpr"]
        for slot in ("font_ascii", "font_hAnsi", "font_cs", "font_eastAsia"):
            fval = nrpr.get(slot)
            if fval and fval != TARGET_FONT:
                bad_style_fonts.add(f"{default_para_style}.{slot}={fval}")

    # 3. Page setup & margins (PAGE-01, PAGE-02)
    page_setup: dict[str, Any] = {}
    content_width_emu = 5274310  # A4 72/90 fallback
    sect_pr = body.find(f"{W}sectPr")
    if sect_pr is None:
        sect_prs = body.findall(f".//{W}sectPr")
        sect_pr = sect_prs[-1] if sect_prs else None

    if sect_pr is not None:
        pg_sz = sect_pr.find(f"{W}pgSz")
        w_dxa = 11906
        if pg_sz is not None:
            w_dxa = int(_w_attr(pg_sz, "w") or "0")
            h_dxa = int(_w_attr(pg_sz, "h") or "0")
            w_pt = w_dxa / 20.0
            h_pt = h_dxa / 20.0
            page_setup["width_pt"] = round(w_pt, 1)
            page_setup["height_pt"] = round(h_pt, 1)
            is_a4 = abs(w_pt - 595.3) <= 2.0 and abs(h_pt - 841.9) <= 2.0
            is_letter = abs(w_pt - 612.0) <= 2.0 and abs(h_pt - 792.0) <= 2.0
            page_setup["paper"] = "A4" if is_a4 else ("Letter" if is_letter else "Custom")
            if w_pt >= h_pt or not (is_a4 or is_letter):
                findings.append(
                    Finding(
                        "FAIL",
                        "ooxml_nonstandard_paper",
                        "ooxml",
                        f"Paper setup ({w_pt:.1f} x {h_pt:.1f} pt) is not portrait A4 or portrait US Letter.",
                    )
                )
            elif is_letter and mode in ("revision_cover_letter", "response_to_reviewers"):
                findings.append(
                    Finding(
                        "WARN",
                        "ooxml_letter_paper_in_a4_mode",
                        "ooxml",
                        f"US Letter paper used in {mode}; A4 portrait (595.3 x 841.9 pt) is the preferred standard unless the journal requires Letter.",
                    )
                )
        pg_mar = sect_pr.find(f"{W}pgMar")
        if pg_mar is not None:
            margins: dict[str, float] = {}
            l_dxa, r_dxa = 1800, 1800
            for side in ("top", "bottom", "left", "right"):
                raw_v = _w_attr(pg_mar, side)
                if raw_v is not None:
                    iv = int(raw_v)
                    margins[side] = round(iv / 20.0, 1)
                    if side == "left":
                        l_dxa = iv
                    elif side == "right":
                        r_dxa = iv
            content_width_emu = max(1, (w_dxa - l_dxa - r_dxa) * 635)
            page_setup["margins_pt"] = margins
            if margins:
                min_m = min(margins.values())
                max_m = max(margins.values())
                if min_m < 54.0 or max_m > 108.0:
                    findings.append(
                        Finding(
                            "FAIL",
                            "ooxml_margins_out_of_bounds",
                            "ooxml",
                            f"Page margin outside hard 54–108 pt bounds ({margins}).",
                        )
                    )
                else:
                    tb_ok = all(63.0 <= margins.get(s, 72.0) <= 75.0 for s in ("top", "bottom"))
                    lr_ok = all(69.0 <= margins.get(s, 90.0) <= 93.0 for s in ("left", "right"))
                    if not (tb_ok and lr_ok):
                        findings.append(
                            Finding(
                                "WARN",
                                "ooxml_margins_off_spec",
                                "ooxml",
                                f"Margins {margins} fall outside clean pass band (T/B 63–75 pt, L/R 69–93 pt).",
                            )
                        )
    else:
        findings.append(
            Finding("WARN", "ooxml_missing_sectpr", "ooxml", "No <w:sectPr> page setup found.")
        )

    # 4. Walk body paragraphs & tables
    font_counter: Counter[str] = Counter()
    size_counter: Counter[float] = Counter()
    body_para_sizes: set[float] = set()
    color_counter: Counter[str] = Counter()
    non_times_examples: list[str] = []
    highlight_examples: list[str] = []
    shading_examples: list[str] = []

    approved_blues = BLUE_THEMES[blue_theme]
    has_black_bold_comment = False
    has_blue_regular_reply = False
    has_blue_italic_quote = False
    unapproved_colors: dict[str, str] = {}
    blue_colors_seen: set[str] = set()

    all_paragraphs: list[str] = []
    author_paragraphs: list[str] = []
    headings: list[str] = []

    consecutive_blanks = 0
    max_consecutive_blanks = 0
    total_blanks = 0
    table_count = 0
    drawings_info: list[dict[str, Any]] = []
    legacy_pict_count = len(doc_xml.findall(f".//{W}pict"))
    estimated_lines = 0.0

    def inspect_paragraph(p_el: ET.Element, in_table: bool = False) -> str:
        nonlocal has_black_bold_comment, has_blue_regular_reply, has_blue_italic_quote
        ppr = p_el.find(f"{W}pPr")
        pstyle = None
        if ppr is not None:
            ps = ppr.find(f"{W}pStyle")
            pstyle = _w_attr(ps, "val")
            pshd = ppr.find(f"{W}shd")
            if pshd is not None:
                pfill = (_w_attr(pshd, "fill") or "").upper()
                if pfill not in ("AUTO", "FFFFFF", ""):
                    shading_examples.append(f"p.shd={pfill}")

        base_rpr = _resolve_style_rpr(pstyle, styles, def_rpr, default_para_style)
        if ppr is not None:
            prpr = ppr.find(f"{W}rPr")
            if prpr is not None:
                base_rpr.update(_parse_rpr(prpr))

        p_text_parts: list[str] = []
        p_author_parts: list[str] = []
        p_has_bold_black = False
        p_has_blue_non_italic = False
        p_has_blue_italic = False
        p_non_bold_black = False

        for r_el in p_el.findall(f".//{W}r"):
            r_text = _extract_run_text(r_el)
            r_rpr = dict(base_rpr)
            r_rpr.update(_parse_rpr(r_el.find(f"{W}rPr")))

            # Highlight check even on whitespace-only runs!
            hl = r_rpr.get("highlight")
            if hl and hl != "none":
                highlight_examples.append(f"highlight={hl} on {repr(r_text[:40])}")

            if r_rpr.get("shading"):
                shading_examples.append(f"run.shd={r_rpr['shading']}")

            # Inspect inline drawings
            for drawing in r_el.findall(f"{W}drawing"):
                inline = drawing.find(f"{WP}inline")
                doc_pr = inline.find(f"{WP}docPr") if inline is not None else None
                extent = inline.find(f"{WP}extent") if inline is not None else None
                blips = drawing.findall(f".//{A}blip")
                for blip in blips:
                    rid = blip.attrib.get(f"{R}embed")
                    if rid:
                        drawings_info.append(
                            {
                                "rid": rid,
                                "doc_pr_id": doc_pr.attrib.get("id") if doc_pr is not None else None,
                                "cx": int(extent.attrib.get("cx", "0")) if extent is not None else 0,
                                "cy": int(extent.attrib.get("cy", "0")) if extent is not None else 0,
                            }
                        )

            if not r_text:
                continue

            p_text_parts.append(r_text)
            if not r_text.strip():
                continue

            # Effective font
            eff_font = (
                r_rpr.get("font_ascii")
                or r_rpr.get("font_hAnsi")
                or r_rpr.get("font_cs")
                or "UNSPECIFIED"
            )
            w_count = max(1, len(r_text.split()))
            font_counter[eff_font] += w_count
            if eff_font != TARGET_FONT and len(non_times_examples) < 5:
                non_times_examples.append(f"{eff_font} on '{r_text.strip()[:30]}'")
            ea_font = r_rpr.get("font_eastAsia")
            if ea_font and ea_font != TARGET_FONT and len(non_times_examples) < 5:
                non_times_examples.append(f"eastAsia:{ea_font} on '{r_text.strip()[:30]}'")

            # Effective size
            eff_sz = float(r_rpr.get("size_pt", 11.0))
            size_counter[eff_sz] += w_count
            if not in_table and len(r_text.split()) >= 8:
                body_para_sizes.add(eff_sz)

            # Effective color & bold/italic role
            eff_col = (r_rpr.get("color") or "AUTO").upper()
            eff_bold = bool(r_rpr.get("bold", False))
            eff_italic = bool(r_rpr.get("italic", False))
            color_counter[eff_col] += w_count

            if mode in ("initial_cover_letter", "revision_cover_letter"):
                if eff_col not in ("000000", "AUTO"):
                    unapproved_colors.setdefault(eff_col, r_text.strip()[:40])
                p_author_parts.append(r_text)
            else:
                if eff_col in ("000000", "AUTO"):
                    if eff_bold:
                        p_has_bold_black = True
                    else:
                        p_non_bold_black = True
                        p_author_parts.append(r_text)
                elif eff_col in approved_blues:
                    blue_colors_seen.add(eff_col)
                    if eff_italic:
                        p_has_blue_italic = True
                    else:
                        p_has_blue_non_italic = True
                    p_author_parts.append(r_text)
                else:
                    unapproved_colors.setdefault(eff_col, r_text.strip()[:40])
                    p_author_parts.append(r_text)

        full_txt = "".join(p_text_parts).strip()
        if not in_table and full_txt:
            if mode == "response_to_reviewers":
                if (
                    p_has_bold_black
                    and not p_non_bold_black
                    and not p_has_blue_non_italic
                    and not p_has_blue_italic
                ):
                    if re.match(
                        r"^(?:Point-by-Point|Response\s+to\s+(?:Reviewer|Referee|Editor)|Reviewer\s*#?\s*\d+\s*:?$|Summary\s+of\s+major)",
                        full_txt,
                        re.I,
                    ):
                        headings.append(full_txt)
                    elif not re.match(
                        r"^(?:Table|Fig(?:ure)?)\s+[A-Za-z0-9.\-]+", full_txt, re.I
                    ):
                        has_black_bold_comment = True
                if p_has_blue_non_italic:
                    has_blue_regular_reply = True
                if p_has_blue_italic:
                    has_blue_italic_quote = True
                if p_author_parts:
                    author_paragraphs.append("".join(p_author_parts).strip())
                elif p_non_bold_black:
                    author_paragraphs.append(full_txt)
            else:
                author_paragraphs.append(full_txt)
        elif in_table and full_txt:
            author_paragraphs.append(full_txt)

        return full_txt

    def inspect_table(tbl_el: ET.Element, tbl_idx: int) -> None:
        tbl_pr = tbl_el.find(f"{W}tblPr")
        tbl_bdrs: dict[str, dict[str, Any] | None] = {}
        if tbl_pr is not None:
            tb = tbl_pr.find(f"{W}tblBorders")
            if tb is not None:
                for side in ("top", "left", "bottom", "right", "insideH", "insideV"):
                    tbl_bdrs[side] = _border_info(tb.find(f"{W}{side}"))

        has_vertical = any(tbl_bdrs.get(s) is not None for s in ("left", "right", "insideV"))
        has_body_h = tbl_bdrs.get("insideH") is not None
        has_shading = False
        shading_vals: set[str] = set()

        rows = tbl_el.findall(f"{W}tr")
        n_rows = len(rows)
        row0_top_bdrs: list[dict[str, Any] | None] = []
        row0_bot_bdrs: list[dict[str, Any] | None] = []
        last_bot_bdrs: list[dict[str, Any] | None] = []

        for r_idx, tr in enumerate(rows):
            cells = tr.findall(f"{W}tc")
            row_texts: list[str] = []
            for tc in cells:
                tc_pr = tc.find(f"{W}tcPr")
                tc_bdrs: dict[str, dict[str, Any] | None] = {}
                if tc_pr is not None:
                    tb = tc_pr.find(f"{W}tcBorders")
                    if tb is not None:
                        for side in ("top", "left", "bottom", "right"):
                            tc_bdrs[side] = _border_info(tb.find(f"{W}{side}"))
                    shd = tc_pr.find(f"{W}shd")
                    if shd is not None:
                        sval = (_w_attr(shd, "val") or "").lower()
                        sfill = (_w_attr(shd, "fill") or "").upper()
                        if sval != "nil" and sfill not in ("AUTO", "FFFFFF", ""):
                            has_shading = True
                            shading_vals.add(sfill)

                if tc_bdrs.get("left") is not None or tc_bdrs.get("right") is not None:
                    has_vertical = True

                if r_idx == 0:
                    row0_top_bdrs.append(tc_bdrs.get("top") or tbl_bdrs.get("top"))
                    row0_bot_bdrs.append(tc_bdrs.get("bottom"))
                else:
                    if tc_bdrs.get("top") is not None:
                        has_body_h = True
                    if r_idx < n_rows - 1 and tc_bdrs.get("bottom") is not None:
                        has_body_h = True
                if r_idx == n_rows - 1:
                    last_bot_bdrs.append(tc_bdrs.get("bottom") or tbl_bdrs.get("bottom"))

                c_parts: list[str] = []
                for p in tc.findall(f"{W}p"):
                    txt = inspect_paragraph(p, in_table=True)
                    if txt:
                        c_parts.append(txt)
                row_texts.append(" ".join(c_parts))
            if any(row_texts):
                all_paragraphs.append(" | ".join(row_texts))

        if has_vertical:
            findings.append(
                Finding(
                    "FAIL",
                    "ooxml_table_vertical_border",
                    "ooxml",
                    f"Table #{tbl_idx} contains vertical borders (left/right/insideV); academic three-line tables forbid all vertical lines.",
                )
            )
        if has_body_h:
            findings.append(
                Finding(
                    "FAIL",
                    "ooxml_table_body_horizontal_border",
                    "ooxml",
                    f"Table #{tbl_idx} contains internal body horizontal borders; three-line tables allow only top, header divider, and bottom rules.",
                )
            )
        if has_shading:
            findings.append(
                Finding(
                    "FAIL",
                    "ooxml_table_cell_shading",
                    "ooxml",
                    f"Table #{tbl_idx} contains non-white cell shading ({sorted(shading_vals)}); three-line tables require a pure white background.",
                )
            )

        top_eff = [b for b in row0_top_bdrs if b is not None]
        if not top_eff:
            findings.append(
                Finding(
                    "FAIL",
                    "ooxml_table_missing_top_rule",
                    "ooxml",
                    f"Table #{tbl_idx} is missing the 1.0 pt top rule.",
                )
            )
        elif any(b["sz"] != 8 for b in top_eff):
            pts = sorted({b["sz_pt"] for b in top_eff})
            findings.append(
                Finding(
                    "WARN",
                    "ooxml_table_top_rule_weight",
                    "ooxml",
                    f"Table #{tbl_idx} top rule is {pts} pt instead of 1.0 pt (sz=8).",
                )
            )

        if n_rows >= 2:
            hdr_eff = [b for b in row0_bot_bdrs if b is not None]
            if not hdr_eff:
                findings.append(
                    Finding(
                        "FAIL",
                        "ooxml_table_missing_header_rule",
                        "ooxml",
                        f"Table #{tbl_idx} is missing the 0.75 pt header divider rule.",
                    )
                )
            elif any(b["sz"] != 6 for b in hdr_eff):
                pts = sorted({b["sz_pt"] for b in hdr_eff})
                findings.append(
                    Finding(
                        "WARN",
                        "ooxml_table_header_rule_weight",
                        "ooxml",
                        f"Table #{tbl_idx} header divider is {pts} pt instead of 0.75 pt (sz=6).",
                    )
                )

        bot_eff = [b for b in last_bot_bdrs if b is not None]
        if not bot_eff:
            findings.append(
                Finding(
                    "FAIL",
                    "ooxml_table_missing_bottom_rule",
                    "ooxml",
                    f"Table #{tbl_idx} is missing the 1.0 pt bottom rule.",
                )
            )
        elif any(b["sz"] != 8 for b in bot_eff):
            pts = sorted({b["sz_pt"] for b in bot_eff})
            findings.append(
                Finding(
                    "WARN",
                    "ooxml_table_bottom_rule_weight",
                    "ooxml",
                    f"Table #{tbl_idx} bottom rule is {pts} pt instead of 1.0 pt (sz=8).",
                )
            )

    for child in body:
        if child.tag == f"{W}p":
            txt = inspect_paragraph(child, in_table=False)
            if not txt and not _has_non_text_content(child):
                total_blanks += 1
                consecutive_blanks += 1
                max_consecutive_blanks = max(max_consecutive_blanks, consecutive_blanks)
            else:
                consecutive_blanks = 0
                if txt:
                    all_paragraphs.append(txt)
                    estimated_lines += max(1.0, len(txt) / 84.0) + 0.55
        elif child.tag == f"{W}tbl":
            consecutive_blanks = 0
            table_count += 1
            inspect_table(child, table_count)

    # Emit OOXML findings
    if bad_style_fonts or non_times_examples:
        details = sorted(bad_style_fonts) + non_times_examples
        findings.append(
            Finding(
                "FAIL",
                "ooxml_non_times_font",
                "ooxml",
                "Non-Times New Roman font detected in styles or runs.",
                evidence="; ".join(details[:6]),
            )
        )

    if highlight_examples:
        findings.append(
            Finding(
                "FAIL",
                "ooxml_highlight",
                "ooxml",
                f"Residual highlight markup detected ({len(highlight_examples)} run(s)); strip all template highlights.",
                evidence="; ".join(highlight_examples[:4]),
            )
        )

    if shading_examples:
        findings.append(
            Finding(
                "FAIL",
                "ooxml_paragraph_shading",
                "ooxml",
                "Non-white paragraph/run shading detected (web-paste artifact such as #EFEFEF is forbidden).",
                evidence="; ".join(sorted(set(shading_examples))[:4]),
            )
        )

    if max_consecutive_blanks >= 2:
        findings.append(
            Finding(
                "FAIL",
                "ooxml_consecutive_blank_paragraphs",
                "ooxml",
                f"Detected {max_consecutive_blanks} consecutive blank spacer paragraphs; use paragraph before/after pt spacing instead.",
            )
        )
    elif (
        (mode == "response_to_reviewers" and len(all_paragraphs) > 0 and (total_blanks / len(all_paragraphs)) > 0.10)
        or (mode != "response_to_reviewers" and total_blanks >= 3)
    ):
        findings.append(
            Finding(
                "WARN",
                "ooxml_blank_spacer_paragraphs",
                "ooxml",
                f"Detected {total_blanks} empty spacer paragraphs ({total_blanks}/{max(1, len(all_paragraphs))}); prefer real paragraph before/after pt spacing.",
            )
        )

    # Font size checks per mode (SIZE-01)
    all_sizes = sorted(size_counter.keys())
    if all_sizes:
        min_sz, max_sz = min(all_sizes), max(all_sizes)
        if min_sz < 8.5 or max_sz > 14.0:
            findings.append(
                Finding(
                    "FAIL",
                    "ooxml_font_size_out_of_bounds",
                    "ooxml",
                    f"Font sizes {all_sizes} pt fall outside hard bounds (8.5–14.0 pt).",
                )
            )
        elif mode == "initial_cover_letter":
            if min_sz < 10.5 or max_sz > 12.0 or len(body_para_sizes) > 1:
                findings.append(
                    Finding(
                        "WARN",
                        "ooxml_font_size_inconsistent",
                        "ooxml",
                        f"Initial cover letter font sizes {all_sizes} pt should be uniform (11.0 pt default, 10.5–12.0 pt allowed).",
                    )
                )
        elif mode == "revision_cover_letter":
            if min_sz < 11.0 or max_sz > 12.5 or len(body_para_sizes) > 1:
                findings.append(
                    Finding(
                        "WARN",
                        "ooxml_font_size_inconsistent",
                        "ooxml",
                        f"Revision cover letter font sizes {all_sizes} pt should be uniform 12.0 pt.",
                    )
                )
        elif mode == "response_to_reviewers":
            allowed_resp_sizes = {9.0, 9.5, 10.0, 10.5, 12.0}
            unexpected_resp = [s for s in all_sizes if s not in allowed_resp_sizes]
            if unexpected_resp:
                findings.append(
                    Finding(
                        "WARN",
                        "ooxml_font_size_inconsistent",
                        "ooxml",
                        f"Response to reviewers contains off-ladder font size(s) {unexpected_resp} pt; expected subset of {{9.0, 9.5, 10.0, 10.5, 12.0}} pt.",
                    )
                )

    # Color coding checks (COLOR-01, COLOR-02)
    if unapproved_colors:
        ev = "; ".join(f"#{k} ('{v}')" for k, v in list(unapproved_colors.items())[:5])
        findings.append(
            Finding(
                "FAIL",
                "ooxml_unapproved_color",
                "ooxml",
                f"Unapproved text color(s) found for mode '{mode}' (blue-theme={blue_theme}).",
                evidence=ev,
            )
        )

    if mode == "response_to_reviewers":
        if len(blue_colors_seen) > 1:
            findings.append(
                Finding(
                    "FAIL",
                    "ooxml_mixed_blue_themes",
                    "ooxml",
                    f"Mixed blue themes detected ({sorted(blue_colors_seen)}); lock strictly to #002FFE or #0070C0.",
                )
            )
        if not has_black_bold_comment:
            findings.append(
                Finding(
                    "FAIL",
                    "ooxml_missing_black_comments",
                    "ooxml",
                    "No 10.5 pt Bold Black (#000000) verbatim reviewer comments detected.",
                )
            )
        if not has_blue_regular_reply:
            findings.append(
                Finding(
                    "FAIL",
                    "ooxml_missing_blue_responses",
                    "ooxml",
                    f"No approved blue ({sorted(approved_blues)}) author response prose detected.",
                )
            )
        full_joined = "\n".join(all_paragraphs)
        if re.search(r"Revised\s+manuscript", full_joined, re.I) and not has_blue_italic_quote:
            findings.append(
                Finding(
                    "WARN",
                    "ooxml_missing_blue_italic_quotes",
                    "ooxml",
                    "Manuscript quotation references appear, but no blue italic verbatim quotation runs were found.",
                )
            )

    # 5. Embedded media, docPr uniqueness, width cap & aspect ratio (IMG-01)
    if legacy_pict_count > 0:
        findings.append(
            Finding(
                "WARN",
                "ooxml_legacy_vml_pict",
                "ooxml",
                f"Found {legacy_pict_count} legacy VML <w:pict> object(s); replace with DrawingML <w:drawing>.",
            )
        )

    if drawings_info:
        rels_map: dict[str, str] = {}
        if doc_rels_xml is not None:
            for rel in doc_rels_xml.findall(f"{REL}Relationship"):
                rid = rel.attrib.get("Id")
                tgt = rel.attrib.get("Target")
                if rid and tgt:
                    rels_map[rid] = tgt
        ct_exts: set[str] = set()
        if ct_xml is not None:
            for d in ct_xml.findall(f"{CT}Default"):
                ext = (d.attrib.get("Extension") or "").lower()
                if ext:
                    ct_exts.add(ext)

        seen_docpr: set[str] = set()
        for dinfo in drawings_info:
            rid = dinfo["rid"]
            dpr = dinfo["doc_pr_id"]
            if dpr:
                if dpr in seen_docpr:
                    findings.append(
                        Finding(
                            "FAIL",
                            "ooxml_duplicate_docpr_id",
                            "ooxml",
                            f"Duplicate wp:docPr id='{dpr}' detected across inline figures.",
                        )
                    )
                seen_docpr.add(dpr)

            tgt = rels_map.get(rid)
            if not tgt:
                findings.append(
                    Finding(
                        "FAIL",
                        "ooxml_broken_image_rel",
                        "ooxml",
                        f"Drawing references missing relationship '{rid}' in word/_rels/document.xml.rels.",
                    )
                )
                continue
            zip_member = f"word/{tgt.lstrip('/')}"
            if zip_member not in names:
                findings.append(
                    Finding(
                        "FAIL",
                        "ooxml_missing_media_part",
                        "ooxml",
                        f"Relationship '{rid}' points to missing archive file '{zip_member}'.",
                    )
                )
                continue
            ext = Path(tgt).suffix.lstrip(".").lower()
            if ext and ext not in ct_exts:
                findings.append(
                    Finding(
                        "FAIL",
                        "ooxml_missing_media_content_type",
                        "ooxml",
                        f"Image extension '.{ext}' is not declared in [Content_Types].xml.",
                    )
                )
            cx, cy = dinfo["cx"], dinfo["cy"]
            if cx > content_width_emu + 12700:
                findings.append(
                    Finding(
                        "WARN",
                        "ooxml_image_exceeds_text_width",
                        "ooxml",
                        f"Image '{zip_member}' width ({cx} EMU) exceeds printable text width ({content_width_emu} EMU).",
                    )
                )
            if cx > 0 and cy > 0 and zip_member in media_bytes:
                dims = _read_image_dims_from_bytes(media_bytes[zip_member])
                if dims is not None:
                    w_px, h_px = dims
                    ratio_err = abs((cx / cy) / (w_px / h_px) - 1.0)
                    if ratio_err > 0.02:
                        findings.append(
                            Finding(
                                "FAIL",
                                "ooxml_image_aspect_distorted",
                                "ooxml",
                                f"Image '{zip_member}' aspect ratio distorted by {ratio_err*100:.1f}% (> 2% limit).",
                            )
                        )

    # 6. Heuristic 1-page fit check for initial_cover_letter
    if mode == "initial_cover_letter" and estimated_lines > 54.0:
        findings.append(
            Finding(
                "WARN",
                "initial_cl_one_page_overflow",
                "layout",
                f"Estimated rendered length ({estimated_lines:.1f} lines) may spill onto Page 2; tighten prose or spacing for strict 1-page fit.",
            )
        )

    return {
        "all_text": "\n\n".join(all_paragraphs),
        "author_text": "\n\n".join(author_paragraphs),
        "headings": headings,
        "metrics": {
            "paragraphs": len(all_paragraphs),
            "blank_paragraphs": total_blanks,
            "max_consecutive_blanks": max_consecutive_blanks,
            "tables": table_count,
            "images": len(drawings_info),
            "page_setup": page_setup,
            "fonts": dict(font_counter),
            "sizes_pt": {str(k): v for k, v in sorted(size_counter.items())},
            "colors": dict(color_counter),
        },
    }


# ---------------------------------------------------------------------------
# Plain-Text / Markdown Parser (Separates Author Replies in Response Mode)
# ---------------------------------------------------------------------------

def _inspect_text_file(path: Path, mode: str) -> dict[str, Any]:
    raw = path.read_text(encoding="utf-8", errors="replace")
    text = re.sub(r"^---\s*\n.*?\n---\s*\n", "", raw, count=1, flags=re.S)
    lines = text.splitlines()
    headings: list[str] = []

    if mode != "response_to_reviewers":
        return {
            "all_text": text,
            "author_text": text,
            "headings": headings,
            "metrics": {"lines": len(lines)},
        }

    author_lines: list[str] = []
    in_reviewer_comment = False
    saw_response_marker = False
    for raw_ln in lines:
        s = raw_ln.strip()
        if re.match(r"^#{1,3}\s+.*(?:Reviewer|Referee|Response\s+to|Editor)", s, re.I):
            headings.append(s.lstrip("#").strip())
            in_reviewer_comment = False
            continue
        if re.match(r"^(?:\*\*)?(?:Response|Author\s+Response)\s*:(?:\*\*)?", s, re.I):
            saw_response_marker = True
            in_reviewer_comment = False
            author_lines.append(s)
            continue
        if re.match(
            r"^(?:\*\*)?(?:Comment\s+[A-Za-z0-9.\-]+|Reviewer\s*#?\s*\d+\s+Comment|#\d+\b)",
            s,
            re.I,
        ):
            in_reviewer_comment = True
            continue
        if not in_reviewer_comment:
            author_lines.append(s)

    author_text = "\n".join(author_lines) if saw_response_marker else text
    return {
        "all_text": text,
        "author_text": author_text,
        "headings": headings,
        "metrics": {"lines": len(lines)},
    }


# ---------------------------------------------------------------------------
# Content, Stance, Structure & Privacy Hygiene Auditor
# ---------------------------------------------------------------------------

def _count_words(text: str) -> int:
    return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’\-]*", text))


def _strip_technical_tokens(text: str) -> str:
    s = URL_RE.sub(" ", text)
    s = EMAIL_RE.sub(" ", s)
    s = DOI_RE.sub(" ", s)
    s = ORCID_RE.sub(" ", s)
    s = PHONE_RE.sub(" ", s)
    s = MS_ID_RE.sub(" ", s)
    return s


def _audit_prose_and_structure(
    *,
    all_text: str,
    author_text: str,
    headings: list[str],
    mode: str,
    isolated_reviewer: bool,
    reviewer_num: int | None,
    revision_tier: str,
    findings: list[Finding],
) -> dict[str, Any]:
    total_words = _count_words(all_text)
    author_words = _count_words(author_text)

    # 1. Word-count budgets (BUDGET-01)
    if mode == "initial_cover_letter":
        if total_words < 180 or total_words > 550:
            findings.append(
                Finding(
                    "FAIL",
                    "word_count_out_of_bounds",
                    "structure",
                    f"Initial cover letter word count ({total_words} words) is far outside target 250–460 words.",
                )
            )
        elif total_words < 250 or total_words > 460:
            findings.append(
                Finding(
                    "WARN",
                    "word_count_budget",
                    "structure",
                    f"Initial cover letter word count ({total_words} words) is outside recommended 250–460 word 1-page budget.",
                )
            )
    elif mode == "revision_cover_letter":
        tier_bounds = {
            "concise": (120, 250),
            "major": (220, 450),
            "resubmission": (220, 450),
            "auto": (120, 450),
        }
        lo, hi = tier_bounds.get(revision_tier, (120, 450))
        if total_words < 80 or total_words > 550:
            findings.append(
                Finding(
                    "FAIL",
                    "word_count_out_of_bounds",
                    "structure",
                    f"Revision cover letter word count ({total_words} words) is far outside target {lo}–{hi} words.",
                )
            )
        elif total_words < lo or total_words > hi:
            findings.append(
                Finding(
                    "WARN",
                    "word_count_budget",
                    "structure",
                    f"Revision cover letter word count ({total_words} words) is outside {revision_tier} tier budget ({lo}–{hi} words).",
                )
            )
    elif mode == "response_to_reviewers":
        if total_words < 80:
            findings.append(
                Finding(
                    "FAIL",
                    "word_count_out_of_bounds",
                    "structure",
                    f"Response to reviewers word count ({total_words} words) is below the 80-word minimum floor.",
                )
            )

    # 2. Mandatory structural elements (STRUCT-01)
    if mode == "initial_cover_letter":
        if not re.search(r"\bDear\s+", all_text):
            findings.append(
                Finding("FAIL", "missing_salutation", "structure", "Missing formal salutation ('Dear ...').")
            )
        if not re.search(r'["“][^"”\n]{10,}["”]|\btitled\b|\bTitle\s*:', all_text, re.I):
            findings.append(
                Finding("FAIL", "missing_manuscript_title", "structure", "Missing explicit manuscript title in opening statement.")
            )
        if not re.search(
            r"\boriginal\b|not\s+been\s+published|not\s+published\s+elsewhere",
            all_text,
            re.I,
        ):
            findings.append(
                Finding(
                    "FAIL",
                    "missing_originality_declaration",
                    "structure",
                    "Missing originality / prior-publication declaration.",
                )
            )
        if not re.search(
            r"not\s+(?:currently\s+)?under\s+(?:consideration|review)|not\s+(?:been\s+)?submitted\s+elsewhere|simultaneous\s+submission",
            all_text,
            re.I,
        ):
            findings.append(
                Finding(
                    "FAIL",
                    "missing_exclusivity_declaration",
                    "structure",
                    "Missing no-simultaneous-submission / exclusivity declaration.",
                )
            )
        if not re.search(
            r"all\s+(?:co-?)?authors?\s+(?:have\s+)?(?:read|reviewed|seen|approved|agreed)",
            all_text,
            re.I,
        ):
            findings.append(
                Finding(
                    "FAIL",
                    "missing_coauthor_approval",
                    "structure",
                    "Missing mandatory co-author approval declaration.",
                )
            )
        if not re.search(
            r"competing\s+(?:[a-z\-]+\s+){0,4}interests?|conflict(?:s)?\s+of\s+interest",
            all_text,
            re.I,
        ):
            findings.append(
                Finding(
                    "WARN",
                    "missing_competing_interests",
                    "structure",
                    "Missing competing/conflict-of-interest declaration.",
                )
            )
        has_close = bool(
            re.search(r"\b(?:Yours\s+)?Sincerely\b|\bBest\s+regards\b|\bRespectfully\b", all_text, re.I)
        )
        has_contact = bool(
            EMAIL_RE.search(all_text) or re.search(r"corresponding\s+author", all_text, re.I)
        )
        if not (has_close and has_contact):
            findings.append(
                Finding(
                    "FAIL",
                    "missing_signoff",
                    "structure",
                    "Missing corresponding-author sign-off ('Sincerely,' + email/contact details).",
                )
            )

    elif mode == "revision_cover_letter":
        has_ms_id = bool(
            MS_ID_RE.search(all_text)
            or re.search(
                r"\b(?:Prior\s+)?Manuscript\s*(?:ID|No\.?|Number)?\s*[:#]?\s*[A-Za-z0-9\-_/]{4,}",
                all_text,
                re.I,
            )
            or re.search(
                r"\bRe\s*:\s*(?:Revision|Resubmission|Transfer|Request\s+for\s+Editorial\s+Reconsideration)\b[^\n]{0,60}[A-Z]{2,}[-\s]?[A-Za-z0-9\-_/]{3,}",
                all_text,
                re.I,
            )
        )
        if not has_ms_id:
            findings.append(
                Finding("FAIL", "missing_manuscript_id", "structure", "Missing Manuscript ID in revision cover letter.")
            )
        if not re.search(r"\bDear\s+", all_text):
            findings.append(
                Finding("FAIL", "missing_salutation", "structure", "Missing formal salutation ('Dear ...').")
            )
        if not re.search(
            r"\brevis(?:ed|ion|ions)\b|point-by-point|addressed\s+(?:all|the)\s+(?:reviewer|editor)",
            all_text,
            re.I,
        ):
            findings.append(
                Finding("FAIL", "missing_revision_confirmation", "structure", "Missing clear revision confirmation statement.")
            )
        if not re.search(
            r"\b(?:Yours\s+)?Sincerely\b|\bBest\s+regards\b|\bRespectfully\b",
            all_text,
            re.I,
        ):
            findings.append(
                Finding("FAIL", "missing_signoff", "structure", "Missing formal sign-off ('Yours sincerely,' / 'Sincerely,').")
            )
        if re.search(r"\battached\s+below\b", all_text, re.I) and not re.search(
            r"\bResponse\s*:", all_text, re.I
        ):
            findings.append(
                Finding(
                    "WARN",
                    "dangling_attached_below",
                    "structure",
                    "Revision cover letter mentions '(attached below)' but contains no point-by-point responses below.",
                )
            )

    elif mode == "response_to_reviewers":
        if not re.search(
            r"Response\s+to\s+(?:Reviewer|Referee|Editor)|Reviewer\s*#?\s*\d+|Referee\s*#?\s*\d+|Comments\s+to\s+(?:the\s+)?Author",
            all_text,
            re.I,
        ):
            findings.append(
                Finding("FAIL", "missing_reviewer_block", "structure", "Missing reviewer/editor section block heading.")
            )
        if not re.search(r"\bResponse\s*:", all_text, re.I):
            findings.append(
                Finding("FAIL", "missing_response_label", "structure", "Missing 'Response:' reply labels.")
            )
        if not re.search(
            r"\b(?:Lines?\s+\d+|Section\s+\d+(?:\.\d+)*|Table\s+(?:S|R)?\d+|Fig(?:ure)?\.?\s+(?:S|R)?\d+|Supplementary)\b",
            author_text,
            re.I,
        ):
            findings.append(
                Finding(
                    "FAIL",
                    "missing_location_pointers",
                    "structure",
                    "Author responses contain no line, section, figure, or table location pointers.",
                )
            )

    # 3. Groveling / Apology / Flattery / Hostile / Hollow checks (STANCE-01..05)
    apology_hits = [m.group(0) for m in APOLOGY_RE.finditer(author_text)]
    if apology_hits:
        findings.append(
            Finding(
                "FAIL",
                "banned_groveling_apology",
                "stance",
                f"Banned apologetic/groveling phrasing detected ({len(apology_hits)} hit(s)). Fix issues directly without apologizing.",
                evidence=", ".join(sorted(set(apology_hits))[:6]),
            )
        )

    hard_flat_hits = [m.group(0) for m in HARD_FLATTERY_RE.finditer(author_text)]
    if hard_flat_hits:
        findings.append(
            Finding(
                "FAIL",
                "banned_journal_flattery",
                "stance",
                f"Banned journal flattery detected ({len(hard_flat_hits)} hit(s)). Replace with concrete scientific fit.",
                evidence=", ".join(sorted(set(hard_flat_hits))[:6]),
            )
        )

    spam_flat_hits = [m.group(0) for m in SPAM_FLATTERY_RE.finditer(author_text)]
    if len(spam_flat_hits) >= 2:
        findings.append(
            Finding(
                "FAIL",
                "banned_flattery_spam",
                "stance",
                f"Repeated sycophantic flattery spam detected ({len(spam_flat_hits)} hits).",
                evidence=", ".join(spam_flat_hits[:6]),
            )
        )
    elif len(spam_flat_hits) == 1:
        findings.append(
            Finding(
                "WARN",
                "flattery_phrase",
                "stance",
                "Sycophantic flattery phrase detected; replace with concise factual uptake.",
                evidence=spam_flat_hits[0],
            )
        )

    # 4. Banned AI hype (STANCE-03)
    hype_hits = [m.group(0) for m in AI_HYPE_RE.finditer(author_text)]
    if hype_hits:
        findings.append(
            Finding(
                "WARN",
                "banned_ai_hype",
                "style",
                f"AI hype or inflated academic phrasing detected ({len(hype_hits)} hit(s)). Use plain, bounded language.",
                evidence=", ".join(sorted(set(hype_hits))[:8]),
            )
        )

    # 5. Banned non-scientific pushback excuses (STANCE-04)
    excuse_hits = [m.group(0) for m in NON_SCIENTIFIC_EXCUSE_RE.finditer(author_text)]
    if excuse_hits:
        findings.append(
            Finding(
                "FAIL",
                "banned_non_scientific_excuse",
                "stance",
                f"Non-scientific refusal excuse (time/funding/budget) detected ({len(excuse_hits)} hit(s)). Ground pushback in design, data, or scope.",
                evidence=", ".join(sorted(set(excuse_hits))[:6]),
            )
        )

    # Hostile rebuke & hollow compliance (STANCE-05)
    hostile_hits = [m.group(0) for m in HOSTILE_REBUKE_RE.finditer(author_text)]
    if hostile_hits:
        findings.append(
            Finding(
                "FAIL",
                "hostile_rebuke",
                "stance",
                "Hostile or scolding rebuttal phrasing detected; restate evidence neutrally.",
                evidence=", ".join(sorted(set(hostile_hits))[:4]),
            )
        )
    if mode == "response_to_reviewers":
        hollow_hits = [m.group(0).strip() for m in HOLLOW_REPLY_RE.finditer(author_text)]
        if hollow_hits:
            findings.append(
                Finding(
                    "WARN",
                    "hollow_compliance_reply",
                    "stance",
                    f"Hollow one-line reply detected without location or explanation ({len(hollow_hits)} hit(s)).",
                    evidence="; ".join(hollow_hits[:4]),
                )
            )

    # 6. Banned English contractions (HYG-01)
    contraction_hits = [m.group(0) for m in CONTRACTIONS_RE.finditer(author_text)]
    if contraction_hits:
        findings.append(
            Finding(
                "FAIL",
                "banned_contractions",
                "style",
                f"Informal English contraction(s) detected ({len(contraction_hits)} hit(s)); expand to formal academic prose.",
                evidence=", ".join(sorted(set(contraction_hits))[:8]),
            )
        )

    # 7. Banned internal codes & underscore strings (HYG-02)
    scrubbed_author = _strip_technical_tokens(author_text)
    underscore_hits = [m.group(0) for m in UNDERSCORE_TOKEN_RE.finditer(scrubbed_author)]
    internal_hits = [m.group(0) for m in INTERNAL_CODE_RE.finditer(scrubbed_author)]
    camel_hits = [
        m.group(0)
        for m in CAMEL_CODE_RE.finditer(scrubbed_author)
        if m.group(0) not in ALLOWED_CAMEL_WORDS
        and not m.group(0).startswith(("Mc", "Mac"))
    ]
    code_hits = sorted(set(underscore_hits + internal_hits + camel_hits))
    if code_hits:
        findings.append(
            Finding(
                "FAIL",
                "banned_internal_codes",
                "hygiene",
                f"Internal code or underscore identifier string(s) detected ({len(code_hits)} unique hit(s)). Replace with plain domain terminology.",
                evidence=", ".join(code_hits[:8]),
            )
        )

    # 8. Unresolved placeholders (HYG-03) — scan FULL document
    placeholder_hits = [m.group(0) for m in PLACEHOLDER_RE.finditer(all_text)]
    if placeholder_hits:
        findings.append(
            Finding(
                "FAIL",
                "unresolved_placeholder",
                "hygiene",
                f"Unresolved template placeholder(s) detected ({len(placeholder_hits)} hit(s)).",
                evidence=", ".join(sorted(set(placeholder_hits))[:8]),
            )
        )

    # 9. Cross-reviewer leakage check (--isolated-reviewer) (ISO-01)
    if isolated_reviewer:
        target = reviewer_num
        if target is None:
            for h in headings:
                m = REVIEWER_NUM_RE.search(h)
                if m:
                    target = int(m.group(1))
                    break
            if target is None:
                m = REVIEWER_NUM_RE.search(all_text)
                target = int(m.group(1)) if m else 1

        leak_hits: list[str] = []
        scan_scope = "\n".join(headings) + "\n" + author_text
        for m in REVIEWER_NUM_RE.finditer(scan_scope):
            if int(m.group(1)) != target:
                leak_hits.append(m.group(0))
        for m in REVIEWER_CODE_RE.finditer(author_text):
            if int(m.group(1)) != target:
                leak_hits.append(m.group(0))
        for m in CROSS_REVIEWER_PHRASE_RE.finditer(author_text):
            leak_hits.append(m.group(0))
        for m in ORDINAL_REVIEWER_RE.finditer(author_text):
            ord_num = ORDINAL_MAP.get(m.group(1).lower())
            if ord_num and ord_num != target:
                leak_hits.append(m.group(0))

        if leak_hits:
            findings.append(
                Finding(
                    "FAIL",
                    "cross_reviewer_leakage",
                    "blindness",
                    f"Cross-reviewer leakage detected in isolated file for Reviewer #{target}.",
                    evidence=", ".join(sorted(set(leak_hits))[:8]),
                )
            )

    # 10. ASCII hyphen in line/numeric ranges & CJK punctuation leaks (HYG-04)
    hyphen_hits = [m.group(0) for m in RANGE_HYPHEN_LABEL_RE.finditer(scrubbed_author)]
    hyphen_hits += [m.group(0) for m in RANGE_HYPHEN_UNIT_RE.finditer(scrubbed_author)]
    if hyphen_hits:
        findings.append(
            Finding(
                "WARN",
                "ascii_hyphen_in_range",
                "typography",
                f"ASCII hyphen '-' used in numeric/line range ({len(hyphen_hits)} hit(s)); replace with en dash '–'.",
                evidence=", ".join(sorted(set(hyphen_hits))[:8]),
            )
        )

    cjk_hits = CJK_LEAK_RE.findall(author_text)
    if cjk_hits:
        findings.append(
            Finding(
                "WARN",
                "cjk_punctuation_leak",
                "typography",
                f"Full-width or CJK character leak detected in English correspondence ({len(cjk_hits)} hit(s)).",
                evidence="".join(sorted(set(cjk_hits))[:8]),
            )
        )

    em_dash_hits = EM_DASH_RE.findall(author_text)
    if em_dash_hits:
        findings.append(
            Finding(
                "WARN",
                "em_dash_in_prose",
                "typography",
                f"Em dash '—' detected in author prose ({len(em_dash_hits)} hit(s)); use commas, colons, parentheses, or separate sentences.",
            )
        )

    ptp_hits = POINT_TO_POINT_TYPO_RE.findall(author_text)
    if ptp_hits:
        findings.append(
            Finding(
                "WARN",
                "point_to_point_typo",
                "typography",
                f"Found 'point-to-point' ({len(ptp_hits)} hit(s)); write 'point-by-point' in journal correspondence.",
            )
        )

    tel_hits = TEL_NO_SPACE_RE.findall(all_text)
    if tel_hits:
        findings.append(
            Finding(
                "WARN",
                "tel_missing_space",
                "typography",
                f"Missing space after 'Tel:' ({len(tel_hits)} hit(s)); format as 'Tel: +...'.",
                evidence=", ".join(tel_hits[:4]),
            )
        )

    stacked_hedge_hits = [m.group(0) for m in STACKED_HEDGE_RE.finditer(author_text)]
    if stacked_hedge_hits:
        findings.append(
            Finding(
                "WARN",
                "stacked_hedges",
                "stance",
                f"Stacked timid hedge detected ({len(stacked_hedge_hits)} hit(s)); use at most one calibrated modal verb.",
                evidence=", ".join(sorted(set(stacked_hedge_hits))[:6]),
            )
        )

    # 11. Local filesystem path privacy check (PRIV-01)
    path_hits = [m.group(0) for m in LOCAL_PATH_RE.finditer(all_text)]
    if path_hits:
        findings.append(
            Finding(
                "FAIL",
                "local_path_leak",
                "privacy",
                f"Local filesystem path detected ({len(path_hits)} hit(s)); remove machine-specific paths before submission.",
                evidence=", ".join(sorted(set(path_hits))[:4]),
            )
        )

    return {
        "total_words": total_words,
        "author_words": author_words,
    }


# ---------------------------------------------------------------------------
# Public Audit Entrypoint & CLI
# ---------------------------------------------------------------------------

def audit_file(
    file_path: Path | str,
    mode: str,
    *,
    isolated_reviewer: bool = False,
    reviewer_num: int | None = None,
    blue_theme: str = "modern",
    revision_tier: str = "auto",
) -> dict[str, Any]:
    path = Path(file_path).resolve()
    if not path.exists():
        raise FileNotFoundError(f"Input file not found: {path}")

    norm_mode = normalize_mode(mode)
    theme = blue_theme.strip().lower()
    if theme not in BLUE_THEMES:
        raise ValueError(f"Unsupported blue_theme '{blue_theme}'. Use modern | classic | any.")

    ext = path.suffix.lower()
    if ext not in (".docx", ".md", ".txt"):
        raise ValueError(f"Unsupported file extension '{ext}'. Expected .docx, .md, or .txt.")

    findings: list[Finding] = []
    if ext == ".docx":
        extracted = _inspect_docx(path, norm_mode, theme, findings)
    else:
        extracted = _inspect_text_file(path, norm_mode)

    word_metrics = _audit_prose_and_structure(
        all_text=extracted["all_text"],
        author_text=extracted["author_text"],
        headings=extracted["headings"],
        mode=norm_mode,
        isolated_reviewer=isolated_reviewer,
        reviewer_num=reviewer_num,
        revision_tier=revision_tier,
        findings=findings,
    )

    fail_count = sum(1 for f in findings if f.severity == "FAIL")
    warn_count = sum(1 for f in findings if f.severity == "WARN")
    if fail_count > 0:
        status = "FAIL"
    elif warn_count > 0:
        status = "PASS_WITH_WARNINGS"
    else:
        status = "READY"

    metrics = dict(extracted.get("metrics", {}))
    metrics.update(word_metrics)

    return {
        "file": str(path),
        "format": ext.lstrip("."),
        "mode": norm_mode,
        "blue_theme": theme,
        "isolated_reviewer": isolated_reviewer,
        "status": status,
        "fail_count": fail_count,
        "warn_count": warn_count,
        "metrics": metrics,
        "findings": [asdict(f) for f in findings],
    }


def format_report_text(report: dict[str, Any]) -> str:
    lines = [
        f"FILE: {report['file']}",
        (
            f"MODE: {report['mode']} | FORMAT: {report['format']} | "
            f"WORDS: {report['metrics'].get('total_words', 0)} "
            f"(author: {report['metrics'].get('author_words', 0)})"
        ),
        f"STATUS: {report['status']} (FAIL={report['fail_count']}, WARN={report['warn_count']})",
    ]
    if report["findings"]:
        lines.append("FINDINGS:")
        for item in report["findings"]:
            ev = f" | evidence: {item['evidence']}" if item.get("evidence") else ""
            lines.append(
                f"  [{item['severity']}] {item['code']} ({item['category']}): {item['message']}{ev}"
            )
    return "\n".join(lines)


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Audit academic cover letters and point-by-point responses "
            "(.docx, .md, .txt) for OOXML formatting, calibrated stance, and hygiene."
        )
    )
    parser.add_argument(
        "positional_input",
        nargs="?",
        help="Path to .docx, .md, or .txt file (optional if --input is provided).",
    )
    parser.add_argument("--input", "-i", dest="input_file", help="Path to .docx, .md, or .txt file.")
    parser.add_argument(
        "--mode",
        required=True,
        help="Document mode: initial_cover_letter | revision_cover_letter | response_to_reviewers.",
    )
    parser.add_argument(
        "--isolated-reviewer",
        action="store_true",
        help="Enforce strict mutual reviewer blindness (flags cross-reviewer references).",
    )
    parser.add_argument(
        "--reviewer-num",
        type=int,
        help="Target reviewer number for --isolated-reviewer (auto-inferred from heading if omitted).",
    )
    parser.add_argument(
        "--blue-theme",
        default="modern",
        choices=["modern", "classic", "any"],
        help="Expected blue palette for response_to_reviewers: modern (#002FFE, default), classic (#0070C0), or any.",
    )
    parser.add_argument(
        "--revision-tier",
        default="auto",
        choices=["auto", "concise", "major", "resubmission"],
        help="Word-count tier for revision_cover_letter: auto (120-450w), concise (120-250w), major (220-450w), or resubmission (220-450w).",
    )
    parser.add_argument(
        "--json-out",
        help="Write structured JSON audit report to this path.",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        dest="print_json",
        help="Print structured JSON audit report to stdout.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    in_str = args.input_file or args.positional_input
    if not in_str:
        print("Error: Provide an input file (.docx, .md, or .txt).", file=sys.stderr)
        return 2

    report = audit_file(
        in_str,
        mode=args.mode,
        isolated_reviewer=args.isolated_reviewer,
        reviewer_num=args.reviewer_num,
        blue_theme=args.blue_theme,
        revision_tier=args.revision_tier,
    )

    if args.json_out:
        out_p = Path(args.json_out).resolve()
        out_p.parent.mkdir(parents=True, exist_ok=True)
        out_p.write_text(
            json.dumps(report, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )

    if args.print_json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print(format_report_text(report))

    return 0 if report["fail_count"] == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
