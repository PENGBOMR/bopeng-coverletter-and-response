#!/usr/bin/env python3
"""Zero-dependency continuous manuscript line-number mapper & JSON backfill tool.

Part of `bopeng-coverletter-and-response` (V1.1). Pure Python 3.10+ standard library.

Matches every verbatim manuscript quotation inside a `response_to_reviewers` JSON
payload against the rendered continuous line map of the final clean manuscript
(exported by `scripts/export_word_lines.ps1` via Microsoft Word COM on Windows,
or supplied as a cross-platform TSV / numbered-line text file via `--line-map`).
"""

from __future__ import annotations

import argparse
import copy
from dataclasses import dataclass
import json
from pathlib import Path
import platform
import re
import subprocess
import sys
import tempfile
from typing import Any
import unicodedata

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import build_correspondence_docx as builder  # noqa: E402

EN_DASH = "\u2013"
DEFAULT_MIN_ELLIPSIS_WORDS = 6
DEFAULT_MAX_ELLIPSIS_PARA_SPAN = 1  # end_para - start_para <= 1 (<= 2 adjacent body paragraphs)
DEFAULT_MAX_ELLIPSIS_LINE_SPAN = 25  # fallback when plain numbered map lacks para_id

_SUP_SUB_MAP = str.maketrans(
    {
        "\u2070": "0", "\u00b9": "1", "\u00b2": "2", "\u00b3": "3", "\u2074": "4",
        "\u2075": "5", "\u2076": "6", "\u2077": "7", "\u2078": "8", "\u2079": "9",
        "\u207a": "+", "\u207b": "-",
        "\u2080": "0", "\u2081": "1", "\u2082": "2", "\u2083": "3", "\u2084": "4",
        "\u2085": "5", "\u2086": "6", "\u2087": "7", "\u2088": "8", "\u2089": "9",
        "\u208a": "+", "\u208b": "-",
        "\u2018": "'", "\u2019": "'", "\u201c": '"', "\u201d": '"',
        "\u00a0": " ",
        "\u001e": "-",  # Word non-breaking hyphen (defensive fallback)
        "\u2011": "-",  # Unicode non-breaking hyphen
        "\u2212": "-",  # Unicode minus sign
    }
)
_DROP_CHARS_RE = re.compile(r"[\u00ad\u001f\u200b\u200c\u200d\ufeff]")
_WS_RE = re.compile(r"\s+")
_ELLIPSIS_SPLIT_RE = re.compile(r"\[\.\.\.\]|\[…\]")
_PLAIN_LINE_RE = re.compile(r"^\s*(\d+)\s*(?:\t|[:|]\s*|\s{2,})(.*)$")

_SI_LOCATION_RE = re.compile(
    r"\bSupplementary\b|\b(?:Section|Table|Fig(?:ure)?|Note|Text|Data|Appendix)\s+S\d+\b",
    re.I,
)
_MAIN_MS_RE = re.compile(r"\b(?:Revised\s+manuscript|Main\s+text|Manuscript)\b", re.I)
_ANY_LINE_REF_RE = re.compile(r"\bLines?\s+\d+", re.I)

_LOC_LINE_TOKEN_RE = re.compile(
    r"(?:"
    r"\bLines?\s+\[[^\]]+\]"
    r"|\bLines?\s+\d+\s*[–\-—]\s*\d+"
    r"|\bLines?\s+\d+(?!\s*(?:and|,)\s*\d+)"
    r"|\[VERIFY[^\]]*\]"
    r")",
    re.I,
)
# Case-insensitive range token; negative lookahead avoids mangling "Lines 10 and 12"
_EXPLICIT_NUM_RANGE_RE = re.compile(
    r"\bLines?\s+(\d+)(?:\s*([–\-—])\s*(\d+))?(?!\s*(?:and|,)\s*\d+)\b",
    re.I,
)


@dataclass(frozen=True)
class RenderedLine:
    line_no: int
    page_no: int
    para_id: int
    kind: str  # body | table | suppressed | media_or_blank
    raw_text: str


@dataclass(frozen=True)
class StreamIndex:
    text: str
    char_line: list[int]
    char_para: list[int]
    optional_hyphens: frozenset[int] = frozenset()


def strip_builder_markup(text: str) -> str:
    """Strip build_correspondence_docx inline markup (**/*/*^{}/_{}) cleanly."""
    spans = builder.parse_inline_spans(text)
    return "".join(span["text"] for span in spans)


def strip_outer_quotes(text: str) -> str:
    """Strip a single matching outer quote pair added around verbatim quotations."""
    s = text.strip()
    pairs = [("\u201c", "\u201d"), ('"', '"')]
    for left, right in pairs:
        if len(s) >= 2 and s.startswith(left) and s.endswith(right):
            return s[1:-1].strip()
    return s


def normalize_for_match(text: str, *, strip_markup: bool = True) -> str:
    """Apply identical strict normalization to manuscript lines and quote strings."""
    s = text
    if strip_markup:
        s = strip_outer_quotes(s)
        s = strip_builder_markup(s)
        s = strip_outer_quotes(s)
    s = unicodedata.normalize("NFC", s)
    s = _DROP_CHARS_RE.sub("", s)
    s = s.translate(_SUP_SUB_MAP)
    s = _WS_RE.sub(" ", s).strip()
    return s


def load_line_map(path: Path) -> tuple[list[RenderedLine], list[str]]:
    """Load TSV (from export_word_lines.ps1) or plain numbered-line text map."""
    raw = path.read_text(encoding="utf-8-sig")
    # Split strictly on \r\n / \n / \r (NOT str.splitlines(), which splits on Word Chr(30)/Chr(31)!)
    raw_lines = raw.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    warnings: list[str] = []
    records: list[RenderedLine] = []

    if not raw_lines:
        raise ValueError(f"Line map file is empty: {path}")

    header = raw_lines[0].strip().lower()
    if header.startswith("line_no\tpage_no\tpara_id\tkind\ttext"):
        for idx, line in enumerate(raw_lines[1:], start=2):
            if not line.strip():
                continue
            parts = line.split("\t", 4)
            if len(parts) < 5:
                raise ValueError(f"Malformed TSV row at line {idx} in {path}: expected 5 tab-separated columns.")
            records.append(
                RenderedLine(
                    line_no=int(parts[0].strip()),
                    page_no=int(parts[1].strip()),
                    para_id=int(parts[2].strip()),
                    kind=parts[3].strip().lower(),
                    raw_text=parts[4],
                )
            )
    elif header.startswith("line_no\tpage_no\tkind\ttext"):
        for idx, line in enumerate(raw_lines[1:], start=2):
            if not line.strip():
                continue
            parts = line.split("\t", 3)
            if len(parts) < 4:
                raise ValueError(f"Malformed 4-column TSV row at line {idx} in {path}.")
            records.append(
                RenderedLine(
                    line_no=int(parts[0].strip()),
                    page_no=int(parts[1].strip()),
                    para_id=0,
                    kind=parts[2].strip().lower(),
                    raw_text=parts[3],
                )
            )
    else:
        for idx, line in enumerate(raw_lines, start=1):
            if not line.strip():
                continue
            m = _PLAIN_LINE_RE.match(line)
            if not m:
                raise ValueError(
                    f"Unrecognized line format at row {idx} in {path}. "
                    "Use TSV from export_word_lines.ps1 or '<line_no>\\t<text>' / '<line_no>: <text>'."
                )
            records.append(
                RenderedLine(
                    line_no=int(m.group(1)),
                    page_no=0,
                    para_id=0,
                    kind="body",
                    raw_text=m.group(2),
                )
            )

    # Continuity check on numbered lines
    prev_no = 0
    for rec in records:
        if rec.line_no > 0:
            if rec.line_no <= prev_no:
                warnings.append(
                    f"Line numbering reset or non-monotonic at line_no={rec.line_no} (after {prev_no}); "
                    "verify continuous Word line numbering is enabled."
                )
            elif prev_no > 0 and rec.line_no != prev_no + 1:
                warnings.append(
                    f"Line numbering gap detected between {prev_no} and {rec.line_no}."
                )
            prev_no = rec.line_no

    return records, warnings


def export_lines_via_word(docx_path: Path, out_tsv: Path, out_pdf: Path | None = None) -> str:
    """Invoke Windows PowerShell Word COM helper to export continuous line map."""
    if platform.system() != "Windows":
        raise RuntimeError(
            "--manuscript-docx requires Windows with Microsoft Word COM. "
            "On Linux/macOS, export a line map TSV or numbered text file and pass --line-map."
        )
    ps1 = SCRIPT_DIR / "export_word_lines.ps1"
    if not ps1.exists():
        raise FileNotFoundError(f"Missing PowerShell Word helper: {ps1}")

    cmd = [
        "powershell",
        "-NoProfile",
        "-ExecutionPolicy",
        "Bypass",
        "-File",
        str(ps1),
        "-DocxPath",
        str(docx_path.resolve()),
        "-OutTsv",
        str(out_tsv.resolve()),
    ]
    if out_pdf is not None:
        cmd.extend(["-OutPdf", str(out_pdf.resolve())])

    proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if proc.returncode != 0:
        raise RuntimeError(
            f"Word COM line export failed (exit {proc.returncode}):\n"
            f"{proc.stderr.strip() or proc.stdout.strip()}\n"
            "Ensure Microsoft Word is installed, or supply a pre-exported map via --line-map."
        )
    return proc.stdout.strip()


def _build_unified_stream(lines: list[RenderedLine]) -> StreamIndex:
    """Build unified character-indexed stream across lines with exact per-boundary hyphen metadata.

    Line-break join rules (within same paragraph or unknown para_id):
      - Previous line ends with `[A-Za-z0-9]-` or `[A-Za-z0-9]–`: join directly without
        inserting a space (handles `Penman-\\nMonteith`, `cross-\\nvalidation`, `1.9–\\n2.4`).
      - When previous line ends specifically with `[A-Za-z]-` AND next line starts `[a-z]`,
        mark that hyphen index in `optional_hyphens` so soft-broken words (`hydro-\\nlogical` ->
        `hydrological`) and compound words (`cross-\\nvalidation` -> `cross-validation`) are
        both resolved accurately on a per-boundary basis.
      - All other line breaks join with a single space.
    """
    chars: list[str] = []
    c_line: list[int] = []
    c_para: list[int] = []
    opt_hyphs: set[int] = set()

    # Re-index distinct positive para_ids densely (1, 2, 3...) so intervening blank/table/suppressed
    # rows in external TSV exports never inflate adjacent body-paragraph distances.
    dense_para_map: dict[int, int] = {}
    next_dense_para = 1

    for rec in lines:
        norm = normalize_for_match(rec.raw_text, strip_markup=False)
        if not norm:
            continue
        if rec.para_id > 0:
            if rec.para_id not in dense_para_map:
                dense_para_map[rec.para_id] = next_dense_para
                next_dense_para += 1
            eff_para = dense_para_map[rec.para_id]
        else:
            eff_para = 0

        if chars:
            prev_ch = chars[-1]
            prev_prev_alnum = len(chars) >= 2 and chars[-2].isalnum()
            prev_prev_alpha = len(chars) >= 2 and chars[-2].isalpha()
            same_or_unknown_para = eff_para == 0 or c_para[-1] == 0 or eff_para == c_para[-1]

            if same_or_unknown_para and prev_prev_alnum and prev_ch in ("-", EN_DASH):
                # Keep '-' or '–' directly with no inserted space (handles Penman-Monteith, 1.9–2.4, cross-validation)
                if prev_ch == "-" and prev_prev_alpha and norm[0].islower():
                    # Soft line-break hyphenation candidate: '-' may also be dropped to rejoin word
                    opt_hyphs.add(len(chars) - 1)
            else:
                chars.append(" ")
                c_line.append(rec.line_no)
                c_para.append(eff_para)

        for ch in norm:
            chars.append(ch)
            c_line.append(rec.line_no)
            c_para.append(eff_para)

    return StreamIndex(
        text="".join(chars),
        char_line=c_line,
        char_para=c_para,
        optional_hyphens=frozenset(opt_hyphs),
    )


class LineCorpus:
    """Indexed numbered-body and non-numbered (table/suppressed) streams."""

    def __init__(self, records: list[RenderedLine]) -> None:
        self.records = records
        body_lines = [r for r in records if r.line_no > 0 and r.kind == "body"]
        non_num_lines = [r for r in records if r.line_no == 0 or r.kind in ("table", "suppressed")]
        numbered_vals = [r.line_no for r in records if r.line_no > 0]
        self.min_line_no = min(numbered_vals) if numbered_vals else 0
        self.max_line_no = max(numbered_vals) if numbered_vals else 0
        self.has_para_ids = any(r.para_id > 0 for r in body_lines)
        self.body = _build_unified_stream(body_lines)
        self.non_numbered = _build_unified_stream(non_num_lines)

    @staticmethod
    def _find_all_unified(stream: StreamIndex, needle: str, start_pos: int = 0) -> list[tuple[int, int]]:
        """Find every exact match in stream, allowing each tracked soft line-break hyphen to stay or drop."""
        if not needle or not stream.text:
            return []
        text = stream.text
        opt = stream.optional_hyphens
        t_len = len(text)
        n_len = len(needle)

        if not opt:
            hits: list[tuple[int, int]] = []
            pos = start_pos
            while True:
                idx = text.find(needle, pos)
                if idx == -1:
                    break
                hits.append((idx, idx + n_len))
                pos = idx + 1
            return hits

        prefix_len = min(8, n_len)
        prefix = needle[:prefix_len]
        candidates: set[int] = set()

        pos = start_pos
        while True:
            idx = text.find(prefix, pos)
            if idx == -1:
                break
            candidates.add(idx)
            pos = idx + 1

        # Include candidate starts where an optional line-break hyphen falls within the first prefix_len chars
        for h in opt:
            if h < start_pos:
                continue
            for back in range(1, prefix_len + 1):
                cand = h - back
                if cand >= start_pos and text[cand] == needle[0]:
                    candidates.add(cand)

        hits = []
        for cand in sorted(candidates):
            ti, ni = cand, 0
            while ni < n_len and ti < t_len:
                if text[ti] == needle[ni]:
                    ti += 1
                    ni += 1
                elif ti in opt:
                    ti += 1
                else:
                    break
            if ni == n_len:
                hits.append((cand, ti))
        return hits

    def _span_info(self, stream: StreamIndex, start_idx: int, end_idx: int) -> tuple[int, int, int, int]:
        s_line = stream.char_line[start_idx]
        e_line = stream.char_line[end_idx - 1]
        s_para = stream.char_para[start_idx]
        e_para = stream.char_para[end_idx - 1]
        return s_line, e_line, s_para, e_para

    def _diagnose_first_diff(self, needle: str) -> str:
        """Locate best matching prefix/anchor and report first differing position."""
        hay = self.body.text
        if not hay or not needle:
            return "Empty manuscript stream or quote text."

        words = needle.split(" ")
        anchor_pos = -1
        needle_anchor_offset = 0

        for win in (6, 5, 4, 3):
            if len(words) < win:
                continue
            for w_start in range(0, min(len(words) - win + 1, 8)):
                frag = " ".join(words[w_start : w_start + win])
                hits = self._find_all_unified(self.body, frag)
                if hits:
                    anchor_pos = hits[0][0]
                    needle_anchor_offset = len(" ".join(words[:w_start])) + (1 if w_start > 0 else 0)
                    break
            if anchor_pos != -1:
                break

        if anchor_pos == -1:
            return f"No 3-word anchor matched in manuscript body (quote starts: '{needle[:70]}')."

        if anchor_pos >= needle_anchor_offset:
            n_idx = 0
            h_idx = anchor_pos - needle_anchor_offset
        else:
            n_idx = needle_anchor_offset
            h_idx = anchor_pos

        while n_idx < len(needle) and h_idx < len(hay):
            if needle[n_idx] == hay[h_idx]:
                n_idx += 1
                h_idx += 1
            elif h_idx in self.body.optional_hyphens:
                h_idx += 1
            else:
                break

        line_hint = (
            self.body.char_line[min(h_idx, len(self.body.char_line) - 1)]
            if self.body.char_line
            else 0
        )
        q_snip = needle[max(0, n_idx - 20) : min(len(needle), n_idx + 35)]
        m_snip = hay[max(0, h_idx - 20) : min(len(hay), h_idx + 35)]
        return (
            f"First mismatch at char {n_idx} (near manuscript Line {line_hint}): "
            f"quote='...{q_snip}...' vs manuscript='...{m_snip}...'"
        )

    def match_quote(
        self,
        raw_quote: str,
        *,
        min_ellipsis_words: int = DEFAULT_MIN_ELLIPSIS_WORDS,
        max_para_span: int = DEFAULT_MAX_ELLIPSIS_PARA_SPAN,
    ) -> dict[str, Any]:
        """Match a single verbatim quote (exact or explicit `[...]` ellipsis) across unified stream."""
        norm_full = normalize_for_match(raw_quote, strip_markup=True)
        if not norm_full:
            return {"status": "NOT_FOUND", "detail": "Quote text is empty after normalization."}

        raw_parts = _ELLIPSIS_SPLIT_RE.split(norm_full)
        if len(raw_parts) == 1:
            hits = self._find_all_unified(self.body, norm_full)
            if len(hits) == 1:
                s_line, e_line, _, _ = self._span_info(self.body, hits[0][0], hits[0][1])
                return {
                    "status": "EXACT",
                    "start_line": s_line,
                    "end_line": e_line,
                    "detail": f"Exact verbatim match ({format_line_range(s_line, e_line)}).",
                }
            if len(hits) > 1:
                ranges = [self._span_info(self.body, s, e)[:2] for s, e in hits]
                return {
                    "status": "AMBIGUOUS",
                    "matches": [format_line_range(a, b) for a, b in ranges],
                    "detail": (
                        f"Quote matched {len(ranges)} locations "
                        f"({', '.join(format_line_range(a, b) for a, b in ranges)}); "
                        "expand the quote by one surrounding clause for uniqueness."
                    ),
                }
            if self._find_all_unified(self.non_numbered, norm_full):
                return {
                    "status": "NOT_LINE_NUMBERED",
                    "detail": (
                        "Matched text falls inside a table or line-number-suppressed block; "
                        "cite by Table/Figure identifier rather than manuscript Lines."
                    ),
                }
            return {
                "status": "NOT_FOUND",
                "detail": self._diagnose_first_diff(norm_full),
            }

        # Explicit [...] or […] ellipsis path
        segments = [p.strip() for p in raw_parts if p.strip()]
        if len(segments) < 2:
            return {
                "status": "INVALID_ELLIPSIS",
                "detail": "Ellipsis marker `[...]` must separate at least two non-empty verbatim segments.",
            }
        for idx, seg in enumerate(segments, start=1):
            w_cnt = len(re.findall(r"\S+", seg))
            if w_cnt < min_ellipsis_words:
                return {
                    "status": "INVALID_ELLIPSIS",
                    "detail": (
                        f"Ellipsis segment #{idx} has only {w_cnt} words "
                        f"(minimum {min_ellipsis_words} words required per segment)."
                    ),
                }

        first_hits = self._find_all_unified(self.body, segments[0])
        if not first_hits:
            if all(self._find_all_unified(self.non_numbered, seg) for seg in segments):
                return {
                    "status": "NOT_LINE_NUMBERED",
                    "detail": "Ellipsis segments match table or suppressed-line text rather than numbered body lines.",
                }
            return {
                "status": "NOT_FOUND",
                "detail": f"Opening ellipsis segment not found: {self._diagnose_first_diff(segments[0])}",
            }

        if len(first_hits) > 1:
            ranges = [self._span_info(self.body, s, e)[:2] for s, e in first_hits]
            return {
                "status": "AMBIGUOUS",
                "matches": [format_line_range(a, b) for a, b in ranges],
                "detail": (
                    f"Opening ellipsis segment is not unique ({len(first_hits)} matches: "
                    f"{', '.join(format_line_range(a, b) for a, b in ranges)})."
                ),
            }

        cur_start, cur_end = first_hits[0]
        start_line, _, start_para, _ = self._span_info(self.body, cur_start, cur_end)
        last_end = cur_end

        for seg_idx, seg in enumerate(segments[1:], start=2):
            next_hits = self._find_all_unified(self.body, seg, start_pos=last_end)
            if not next_hits:
                return {
                    "status": "NOT_FOUND",
                    "detail": (
                        f"Ellipsis segment #{seg_idx} not found after opening segment: "
                        f"{self._diagnose_first_diff(seg)}"
                    ),
                }
            _, last_end = next_hits[0]

        _, end_line, _, end_para = self._span_info(self.body, cur_start, last_end)
        if self.has_para_ids and start_para > 0 and end_para > 0:
            if (end_para - start_para) > max_para_span:
                return {
                    "status": "INVALID_ELLIPSIS",
                    "detail": (
                        f"Ellipsis spans {end_para - start_para + 1} body paragraphs "
                        f"(Lines {start_line}{EN_DASH}{end_line}); maximum allowed is "
                        f"{max_para_span + 1} adjacent body paragraphs."
                    ),
                }
        elif (end_line - start_line) > DEFAULT_MAX_ELLIPSIS_LINE_SPAN:
            return {
                "status": "INVALID_ELLIPSIS",
                "detail": (
                    f"Ellipsis spans {end_line - start_line + 1} lines without paragraph metadata "
                    f"(maximum {DEFAULT_MAX_ELLIPSIS_LINE_SPAN} lines)."
                ),
            }

        return {
            "status": "ELLIPSIS_OK",
            "start_line": start_line,
            "end_line": end_line,
            "detail": f"Verified ellipsis match ({format_line_range(start_line, end_line)}).",
        }


def format_line_range(start_line: int, end_line: int) -> str:
    """Format canonical single-line or en-dash multi-line anchor."""
    if start_line == end_line:
        return f"Line {start_line}"
    return f"Lines {start_line}{EN_DASH}{end_line}"


def is_si_location(location: str) -> bool:
    """Return True when location refers strictly to Supplementary Information."""
    if not location:
        return False
    return bool(_SI_LOCATION_RE.search(location)) and not bool(_MAIN_MS_RE.search(location))


def update_location_string(old_location: str, start_line: int, end_line: int) -> str:
    """Replace line-number/placeholder segment while preserving section prefix."""
    new_range = format_line_range(start_line, end_line)
    loc = old_location.strip()
    if not loc:
        return f"Revised manuscript, {new_range}"

    has_trailing_colon = loc.endswith(":")
    core = loc[:-1].rstrip() if has_trailing_colon else loc

    if _LOC_LINE_TOKEN_RE.search(core):
        updated = _LOC_LINE_TOKEN_RE.sub(new_range, core, count=1)
    else:
        sep = " " if core.endswith(",") else ", "
        updated = f"{core}{sep}{new_range}"

    return f"{updated}:" if has_trailing_colon else updated


def extract_explicit_line_range(location: str) -> str | None:
    """Extract explicit numeric range token ('Line N' or 'Lines X–Y') if present."""
    m = _EXPLICIT_NUM_RANGE_RE.search(location or "")
    if not m:
        return None
    return m.group(0)


def _iter_quote_entries(payload: dict[str, Any]) -> list[dict[str, Any]]:
    """Collect references to every quote dict in sections -> comments -> quotes/quotations/blocks."""
    entries: list[dict[str, Any]] = []
    sections = payload.get("sections") or []
    for s_idx, sec in enumerate(sections, start=1):
        sec_heading = str(sec.get("heading") or f"Section {s_idx}")
        for c_idx, comment in enumerate(sec.get("comments") or [], start=1):
            c_id = str(comment.get("id") or f"Comment {c_idx}")
            for field_name in ("quotes", "quotations"):
                q_list = comment.get(field_name)
                if isinstance(q_list, list):
                    for q_idx, q_obj in enumerate(q_list, start=1):
                        if not isinstance(q_obj, dict):
                            continue
                        loc_key = "location" if "location" in q_obj else ("label" if "label" in q_obj else "location")
                        entries.append(
                            {
                                "section": sec_heading,
                                "comment_id": c_id,
                                "slot": f"{field_name}[{q_idx - 1}]",
                                "obj": q_obj,
                                "loc_key": loc_key,
                            }
                        )
            blocks = comment.get("blocks")
            if isinstance(blocks, list):
                for b_idx, blk in enumerate(blocks):
                    if isinstance(blk, dict) and str(blk.get("type", "")).lower() == "quote":
                        loc_key = "location" if "location" in blk else ("label" if "label" in blk else "location")
                        entries.append(
                            {
                                "section": sec_heading,
                                "comment_id": c_id,
                                "slot": f"blocks[{b_idx}]",
                                "obj": blk,
                                "loc_key": loc_key,
                            }
                        )
    return entries


def _iter_inline_text_slots(payload: dict[str, Any]) -> list[tuple[str, Any, Any]]:
    """Return mutable (where_label, container, key_or_index) for author prose & summary table cells."""
    slots: list[tuple[str, Any, Any]] = []

    smc = payload.get("summary_of_major_changes")
    if isinstance(smc, dict) and isinstance(smc.get("rows"), list):
        for r_idx, row in enumerate(smc["rows"], start=1):
            if isinstance(row, list):
                for c_idx, cell in enumerate(row):
                    if isinstance(cell, str):
                        slots.append((f"summary_of_major_changes row {r_idx} col {c_idx + 1}", row, c_idx))

    for s_idx, sec in enumerate(payload.get("sections") or [], start=1):
        for c_idx, comment in enumerate(sec.get("comments") or [], start=1):
            c_id = str(comment.get("id") or f"Section {s_idx} Comment {c_idx}")
            resp = comment.get("response")
            if isinstance(resp, list):
                for i, para in enumerate(resp):
                    if isinstance(para, str):
                        slots.append((f"{c_id} response[{i}]", resp, i))
            elif isinstance(resp, str):
                slots.append((f"{c_id} response", comment, "response"))

            blocks = comment.get("blocks")
            if isinstance(blocks, list):
                for i, blk in enumerate(blocks):
                    if isinstance(blk, dict) and str(blk.get("type", "")).lower() in ("paragraph", "prose", "bullet"):
                        if isinstance(blk.get("text"), str):
                            slots.append((f"{c_id} blocks[{i}]", blk, "text"))

            if isinstance(comment.get("closing"), str):
                slots.append((f"{c_id} closing", comment, "closing"))

    return slots


def _audit_or_sync_inline_references(
    payload: dict[str, Any],
    corpus: LineCorpus,
    range_remap: dict[str, str],
    verified_ranges: set[str],
    *,
    apply_replacements: bool,
) -> tuple[int, list[dict[str, str]], list[str]]:
    """Verify (and optionally sync) inline `Lines X–Y` refs in author prose & summary_of_major_changes.

    Returns (replaced_count, inline_failures, warnings).
    """
    replaced_count = 0
    inline_failures: list[dict[str, str]] = []
    warnings: list[str] = []

    for where, container, key in _iter_inline_text_slots(payload):
        text = container[key]

        def _visit(m: re.Match[str]) -> str:
            nonlocal replaced_count
            token = m.group(0)
            s_num = int(m.group(1))
            dash = m.group(2)
            e_num = int(m.group(3)) if m.group(3) else s_num
            canon = format_line_range(s_num, e_num)

            # Match case-insensitively against old->new remap keys when numbers actually changed
            target = range_remap.get(token.lower()) or range_remap.get(canon.lower())
            if target is not None and target.lower() != canon.lower():
                if apply_replacements:
                    replaced_count += 1
                    return target
                inline_failures.append(
                    {
                        "code": "STALE_INLINE_REF",
                        "where": where,
                        "detail": f"Stale inline line reference '{token}' in {where}; expected '{target}'.",
                    }
                )
                return token

            # Check invalid reversed or out-of-bounds line numbers
            if e_num < s_num or (corpus.max_line_no > 0 and (s_num < 1 or e_num > corpus.max_line_no)):
                inline_failures.append(
                    {
                        "code": "OUT_OF_RANGE_INLINE_REF",
                        "where": where,
                        "detail": (
                            f"Inline reference '{token}' in {where} falls outside rendered manuscript "
                            f"bounds (1{EN_DASH}{corpus.max_line_no})."
                        ),
                    }
                )
                return token

            # Check ASCII hyphen or em dash in multi-line range
            if dash is not None and dash != EN_DASH:
                if apply_replacements and canon in verified_ranges:
                    replaced_count += 1
                    return canon
                inline_failures.append(
                    {
                        "code": "ASCII_HYPHEN_INLINE_REF",
                        "where": where,
                        "detail": f"Inline reference '{token}' in {where} must use an en dash ('{canon}').",
                    }
                )
                return token

            if canon not in verified_ranges:
                warnings.append(
                    f"Unquoted inline reference '{token}' in {where} (within manuscript lines "
                    f"1{EN_DASH}{corpus.max_line_no}, but not backed by a quote block in this JSON; verify manually)."
                )
            return token

        new_text = _EXPLICIT_NUM_RANGE_RE.sub(_visit, text)
        if apply_replacements and new_text != text:
            container[key] = new_text

    return replaced_count, inline_failures, warnings


def process_response_payload(
    payload: dict[str, Any],
    corpus: LineCorpus,
    *,
    write_updates: bool = False,
    sync_inline_refs: bool = True,
    min_ellipsis_words: int = DEFAULT_MIN_ELLIPSIS_WORDS,
) -> tuple[dict[str, Any], dict[str, Any]]:
    """Audit (and optionally backfill) all quotes and inline line refs inside a response JSON payload."""
    working = copy.deepcopy(payload)
    entries = _iter_quote_entries(working)
    results: list[dict[str, Any]] = []
    verified_ranges: set[str] = set()
    remap_candidates: dict[str, set[str]] = {}

    fail_count = 0
    stale_count = 0
    updated_count = 0
    skipped_si_count = 0

    for entry in entries:
        q_obj = entry["obj"]
        loc_key = entry["loc_key"]
        old_loc = str(q_obj.get(loc_key) or "")
        q_text = str(q_obj.get("text") or "")

        item_report: dict[str, Any] = {
            "section": entry["section"],
            "comment_id": entry["comment_id"],
            "slot": entry["slot"],
            "old_location": old_loc,
            "new_location": old_loc,
        }

        if is_si_location(old_loc):
            if _ANY_LINE_REF_RE.search(old_loc):
                item_report["status"] = "SI_LINE_NUMBER_FORBIDDEN"
                item_report["detail"] = (
                    "Supplementary Information anchor must not cite main-manuscript line numbers; "
                    "use SI-native section/table/figure labels only."
                )
                fail_count += 1
            else:
                item_report["status"] = "SKIPPED_SI"
                item_report["detail"] = "Supplementary Information quotation skipped from main-text line check."
                skipped_si_count += 1
            results.append(item_report)
            continue

        match = corpus.match_quote(q_text, min_ellipsis_words=min_ellipsis_words)
        status = match["status"]
        item_report["status"] = status
        item_report["detail"] = match["detail"]

        if status in ("EXACT", "ELLIPSIS_OK"):
            s_line = int(match["start_line"])
            e_line = int(match["end_line"])
            new_range = format_line_range(s_line, e_line)
            new_loc = update_location_string(old_loc, s_line, e_line)
            verified_ranges.add(new_range)

            item_report["start_line"] = s_line
            item_report["end_line"] = e_line
            item_report["new_location"] = new_loc
            item_report["location_changed"] = (new_loc.rstrip(":") != old_loc.rstrip(":"))

            old_explicit = extract_explicit_line_range(old_loc)
            if old_explicit:
                remap_candidates.setdefault(old_explicit.lower(), set()).add(new_range)
                m_old = _EXPLICIT_NUM_RANGE_RE.search(old_explicit)
                if m_old:
                    os_num = int(m_old.group(1))
                    oe_num = int(m_old.group(3)) if m_old.group(3) else os_num
                    remap_candidates.setdefault(format_line_range(os_num, oe_num).lower(), set()).add(new_range)

            if item_report["location_changed"]:
                if write_updates:
                    q_obj[loc_key] = new_loc
                    updated_count += 1
                else:
                    stale_count += 1
                    item_report["status"] = "STALE_LOCATION"
                    item_report["detail"] = (
                        f"{match['detail']} Existing location '{old_loc}' differs from verified '{new_loc}'."
                    )
        else:
            if "matches" in match:
                item_report["matches"] = match["matches"]
            fail_count += 1

        results.append(item_report)

    range_remap: dict[str, str] = {}
    inline_warnings: list[str] = []
    for old_k, new_vals in remap_candidates.items():
        if len(new_vals) == 1:
            range_remap[old_k] = next(iter(new_vals))
        else:
            inline_warnings.append(
                f"Ambiguous inline range remap for '{old_k}' -> {sorted(new_vals)}; skipped automatic inline replacement."
            )

    inline_replaced, inline_failures, sync_warns = _audit_or_sync_inline_references(
        working,
        corpus,
        range_remap,
        verified_ranges,
        apply_replacements=(write_updates and sync_inline_refs),
    )
    inline_warnings.extend(sync_warns)

    overall_ok = (
        fail_count == 0
        and len(inline_failures) == 0
        and (stale_count == 0 if not write_updates else True)
    )
    report = {
        "status": "READY" if overall_ok else "FAIL",
        "mode": "write" if write_updates else "check_only",
        "total_quotes": len(entries),
        "verified_quotes": sum(1 for r in results if r["status"] in ("EXACT", "ELLIPSIS_OK")),
        "skipped_si": skipped_si_count,
        "updated_locations": updated_count,
        "stale_locations": stale_count,
        "failed_quotes": fail_count,
        "inline_refs_synced": inline_replaced,
        "inline_failures": inline_failures,
        "warnings": inline_warnings,
        "quotes": results,
    }
    return working, report


def print_report(report: dict[str, Any], map_warnings: list[str]) -> None:
    """Print concise human-readable line-mapping audit report."""
    print(
        f"STATUS: {report['status']} "
        f"(total={report['total_quotes']}, verified={report['verified_quotes']}, "
        f"skipped_si={report['skipped_si']}, updated={report['updated_locations']}, "
        f"stale={report['stale_locations']}, failed={report['failed_quotes']}, "
        f"inline_synced={report['inline_refs_synced']}, inline_fail={len(report.get('inline_failures', []))})"
    )
    for w in map_warnings + report.get("warnings", []):
        print(f"  [WARN] {w}")
    for inf in report.get("inline_failures", []):
        print(f"  [{inf['code']}] {inf['where']}: {inf['detail']}")
    for q in report["quotes"]:
        loc_note = (
            f"{q['old_location']} -> {q['new_location']}"
            if q.get("old_location") != q.get("new_location")
            else q.get("old_location", "")
        )
        print(f"  [{q['status']}] {q['comment_id']} ({q['slot']}): {loc_note}")
        if q["status"] not in ("EXACT", "ELLIPSIS_OK", "SKIPPED_SI"):
            print(f"      {q['detail']}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description=(
            "Verify verbatim manuscript quotations in a response_to_reviewers JSON payload "
            "against Word continuous line numbers and optionally backfill exact Lines X–Y anchors."
        )
    )
    parser.add_argument(
        "--response-json",
        required=True,
        help="Path to response_to_reviewers JSON payload.",
    )
    src_group = parser.add_mutually_exclusive_group(required=True)
    src_group.add_argument(
        "--line-map",
        help="Path to continuous line-map TSV (from export_word_lines.ps1) or numbered-line text file.",
    )
    src_group.add_argument(
        "--manuscript-docx",
        help="Path to final clean manuscript .docx (Windows + Microsoft Word COM required).",
    )
    parser.add_argument(
        "--export-tsv",
        help="Optional path to save the TSV exported by --manuscript-docx for reuse.",
    )
    parser.add_argument(
        "--export-pdf",
        help="Optional path to export the matching continuous-line-numbered PDF via Word COM.",
    )
    parser.add_argument(
        "--out-json",
        help="Write backfilled JSON to this new path (must differ from --response-json). Omit for --check-only.",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Allow overwriting an existing --out-json target file (still refuses to overwrite --response-json).",
    )
    parser.add_argument(
        "--check-only",
        action="store_true",
        help="Audit only without writing JSON (default when --out-json is omitted).",
    )
    parser.add_argument(
        "--allow-partial",
        action="store_true",
        help="Allow writing --out-json even when one or more quotes or inline refs failed verification.",
    )
    parser.add_argument(
        "--no-sync-inline-refs",
        action="store_true",
        help="When writing --out-json, update only quote locations without syncing inline prose/table line ranges.",
    )
    parser.add_argument(
        "--min-ellipsis-words",
        type=int,
        default=DEFAULT_MIN_ELLIPSIS_WORDS,
        help=f"Minimum words per `[...]` ellipsis segment (default: {DEFAULT_MIN_ELLIPSIS_WORDS}).",
    )
    parser.add_argument(
        "--report-json",
        help="Optional path to write full machine-readable JSON audit report (must differ from --response-json).",
    )
    args = parser.parse_args(argv)

    resp_path = Path(args.response_json)
    if not resp_path.exists():
        print(f"ERROR: Response JSON not found: {resp_path}", file=sys.stderr)
        return 1
    resp_resolved = resp_path.resolve()

    write_updates = bool(args.out_json) and not args.check_only
    out_json_path: Path | None = None
    if write_updates:
        out_json_path = Path(args.out_json)
        if out_json_path.resolve() == resp_resolved:
            print(
                "ERROR: --out-json must point to a new file path; refusing to overwrite --response-json in place.",
                file=sys.stderr,
            )
            return 1
        if out_json_path.exists() and not args.force:
            print(
                f"ERROR: Output file already exists: {out_json_path} (pass --force to overwrite).",
                file=sys.stderr,
            )
            return 1

    rep_path: Path | None = None
    if args.report_json:
        rep_path = Path(args.report_json)
        if rep_path.resolve() == resp_resolved or (
            out_json_path is not None and rep_path.resolve() == out_json_path.resolve()
        ):
            print(
                "ERROR: --report-json must not point to --response-json or --out-json.",
                file=sys.stderr,
            )
            return 1

    payload = json.loads(resp_path.read_text(encoding="utf-8-sig"))

    temp_dir_obj: tempfile.TemporaryDirectory[str] | None = None
    try:
        if args.line_map:
            line_map_path = Path(args.line_map)
        else:
            ms_docx = Path(args.manuscript_docx)
            if not ms_docx.exists():
                print(f"ERROR: Manuscript .docx not found: {ms_docx}", file=sys.stderr)
                return 1
            if args.export_tsv:
                line_map_path = Path(args.export_tsv)
            else:
                temp_dir_obj = tempfile.TemporaryDirectory()
                line_map_path = Path(temp_dir_obj.name) / "word_lines.tsv"
            out_pdf = Path(args.export_pdf) if args.export_pdf else None
            export_msg = export_lines_via_word(ms_docx, line_map_path, out_pdf=out_pdf)
            print(f"[WORD_EXPORT] {export_msg}")

        records, map_warnings = load_line_map(line_map_path)
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    finally:
        if temp_dir_obj is not None:
            temp_dir_obj.cleanup()

    corpus = LineCorpus(records)
    updated_payload, report = process_response_payload(
        payload,
        corpus,
        write_updates=write_updates,
        sync_inline_refs=not args.no_sync_inline_refs,
        min_ellipsis_words=args.min_ellipsis_words,
    )
    report["line_map_warnings"] = map_warnings

    if write_updates and out_json_path is not None:
        total_errors = report["failed_quotes"] + len(report["inline_failures"])
        if total_errors == 0 or args.allow_partial:
            out_json_path.parent.mkdir(parents=True, exist_ok=True)
            out_json_path.write_text(
                json.dumps(updated_payload, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8",
            )
        else:
            print(
                f"[SKIP_WRITE] Not writing {out_json_path} because {total_errors} verification error(s) occurred "
                "(pass --allow-partial to force writing partial backfills).",
                file=sys.stderr,
            )

    if rep_path is not None:
        rep_path.parent.mkdir(parents=True, exist_ok=True)
        rep_path.write_text(
            json.dumps(report, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )

    print_report(report, map_warnings)
    return 0 if report["status"] == "READY" else 1


if __name__ == "__main__":
    raise SystemExit(main())
