#!/usr/bin/env python3
"""Comprehensive zero-dependency self-test suite for `bopeng-coverletter-and-response`.

Uses ONLY Python 3.10+ standard library modules (`unittest`, `tempfile`, `zlib`,
`struct`, `zipfile`, `xml.etree.ElementTree`, `subprocess`, `json`, `re`).

Verifies:
  1. CLI `--print-schema` for all 3 modes (+ `all`).
  2. Clean end-to-end `.docx` generation & `STATUS == READY (FAIL=0, WARN=0)`
     audit for all 3 modes (Initial CL, Revision CL, Response to Reviewers
     with BOTH three-line tables AND a dynamically generated inline PNG image
     embedded via `w:drawing`, plus classic `#0070C0` blue theme & `--isolated-reviewer`).
  3. All ready-to-run synthetic JSON payloads in `references/synthetic_exemplar_bank.md`.
  4. Detection of EVERY major OOXML defect class (stray Calibri/SimSun, yellow
     highlight, paragraph shading, tracking ON, residual revisions/comments,
     consecutive blank paragraphs, vertical/body table borders, cell shading,
     stray colors, distorted image aspect ratio).
  5. Detection of EVERY major prose/stance/structure/privacy defect class
     (groveling apology, flattery spam, AI hype, time/funding excuse,
     contractions, internal codes & underscores, unresolved placeholders,
     cross-reviewer leak, missing declarations, ASCII hyphen in line ranges).
  6. `SKILL.md` YAML frontmatter & resolution of all `./relative` links.
"""

from __future__ import annotations

import json
from pathlib import Path
import re
import struct
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
import zipfile
import zlib

SKILL_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = SKILL_ROOT / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

import audit_correspondence as auditor  # noqa: E402
import build_correspondence_docx as builder  # noqa: E402
import map_manuscript_lines as line_mapper  # noqa: E402

W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
W = f"{{{W_NS}}}"
WP_NS = "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
WP = f"{{{WP_NS}}}"


# ---------------------------------------------------------------------------
# Pure-Stdlib Minimal Valid PNG Generator (No Pillow Required)
# ---------------------------------------------------------------------------

def make_valid_png(width: int = 160, height: int = 80) -> bytes:
    """Create a minimal valid RGB PNG binary using stdlib struct + zlib."""

    def chunk(tag: bytes, payload: bytes) -> bytes:
        crc = zlib.crc32(tag + payload) & 0xFFFFFFFF
        return struct.pack(">I", len(payload)) + tag + payload + struct.pack(">I", crc)

    ihdr = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    # Each scanline: filter byte (0) + RGB triples
    raw_rows = bytearray()
    for y in range(height):
        raw_rows.append(0)
        for x in range(width):
            raw_rows.extend((40, 110, 180 if (x + y) % 2 == 0 else 140))
    idat = zlib.compress(bytes(raw_rows), level=6)
    return (
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", ihdr)
        + chunk(b"IDAT", idat)
        + chunk(b"IEND", b"")
    )


def mutate_docx_zip(
    src_docx: Path,
    dst_docx: Path,
    replacements: dict[str, bytes | str] | None = None,
    additions: dict[str, bytes | str] | None = None,
) -> Path:
    """Copy a .docx archive while replacing or adding specified ZIP members."""
    repl = replacements or {}
    adds = additions or {}
    with zipfile.ZipFile(src_docx, "r") as zin, zipfile.ZipFile(
        dst_docx, "w", compression=zipfile.ZIP_DEFLATED
    ) as zout:
        for item in zin.infolist():
            if item.filename in repl:
                data = repl[item.filename]
                zout.writestr(item.filename, data.encode("utf-8") if isinstance(data, str) else data)
            else:
                zout.writestr(item, zin.read(item.filename))
        for fname, data in adds.items():
            zout.writestr(fname, data.encode("utf-8") if isinstance(data, str) else data)
    return dst_docx


# ---------------------------------------------------------------------------
# Clean Synthetic Specs (100% Fictional)
# ---------------------------------------------------------------------------

def sample_initial_cl_spec() -> dict:
    return {
        "mode": "initial_cover_letter",
        "paper": "a4",
        "margins": "wide_sides",
        "font_size_pt": 11.0,
        "metadata": {"author": "Lin Wei", "title": "Initial Submission Cover Letter"},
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
            (
                "Earth system models commonly infer belowground carbon allocation in "
                "grasslands from topsoil measurements (0–30 cm) and apply fixed "
                "root-to-shoot ratios across climates. However, sparse direct "
                "observations below 30 cm leave total profile carbon inputs poorly "
                "constrained. Here, we compiled 640 minirhizotron and sequential-coring "
                "records from 42 temperate grassland sites spanning 2005–2024 and "
                "combined depth-specific turnover modeling with hierarchical "
                "mixed-effects regression to quantify fine-root production down to 100 cm."
            ),
            (
                "Across all sites, annual fine-root carbon input to 100 cm averaged "
                "318 ± 46 g C m^{-2} yr^{-1}, with 44% (140 ± 28 g C m^{-2} yr^{-1}) "
                "occurring between 30 and 100 cm. Subsoil root turnover scaled more "
                "strongly with growing-season water deficit than with mean annual "
                "temperature, explaining 58% of cross-site variance in deep carbon "
                "input. Replacing fixed topsoil-extrapolated parameters with "
                "depth-specific turnover rates reduced model bias in subsoil organic "
                "carbon stocks by 31% across independent validation sites."
            ),
            (
                "These findings directly serve readers of *Journal of Applied Ecosystem "
                "Biogeochemistry* interested in belowground carbon accounting, "
                "soil-profile parameterization, and grassland drought responses. By "
                "providing an open, profile-wide benchmark dataset alongside empirical "
                "equations, the study supports improved land-surface carbon budgeting."
            ),
        ],
        "declarations": (
            "This manuscript is original, has not been published elsewhere, and is not "
            "under consideration by another journal. All authors have reviewed and "
            "approved the final version and agree to its submission to *Journal of "
            "Applied Ecosystem Biogeochemistry*. The authors declare no competing "
            "financial or non-financial interests. All compiled records and analysis "
            "scripts are archived as detailed in the Data Availability statement."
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
    }


def sample_revision_cl_spec() -> dict:
    return {
        "mode": "revision_cover_letter",
        "paper": "a4",
        "margins": "wide_sides",
        "font_size_pt": 12.0,
        "metadata": {"author": "Lin Wei", "title": "Revision Cover Letter"},
        "manuscript_id": "JAEB-D-26-01482",
        "manuscript_title": "Subsoil root turnover accounts for nearly half of annual organic carbon inputs in temperate grasslands",
        "journal": "Journal of Applied Ecosystem Biogeochemistry",
        "salutation": "Dear Prof. Lindholm,",
        "opening": (
            "Thank you for handling our manuscript and coordinating the peer-review "
            "evaluation. We submit our revised manuscript to *Journal of Applied "
            "Ecosystem Biogeochemistry* together with point-by-point responses addressing "
            "every comment across the main text, figures, tables, and Supplementary Information."
        ),
        "major_changes": [
            {
                "label": "Site-clustered uncertainty quantification",
                "detail": (
                    "Added 1,000-iteration site-clustered bootstrap 95% confidence "
                    "intervals for all topsoil (0–30 cm) and subsoil (30–100 cm) fine-root "
                    "carbon inputs in Methods Section 2.4 and Results Section 3.1."
                ),
            },
            {
                "label": "Spatial cross-validation benchmark",
                "detail": (
                    "Evaluated five-fold spatial block cross-validation alongside random "
                    "ten-fold validation (Supplementary Table S3) to report out-of-cluster "
                    "prediction uncertainty explicitly."
                ),
            },
            {
                "label": "Empirical scope boundary",
                "detail": (
                    "Restricted inference explicitly to temperate mineral-soil grasslands "
                    "with direct 0–100 cm observations and consolidated residual "
                    "extrapolation boundaries once in Discussion Section 4.4."
                ),
            },
        ],
        "package_files": [
            "revised manuscript (clean copy)",
            "revised manuscript with tracked changes",
            "point-by-point response to reviewers",
            "updated figures and supplementary tables",
        ],
        "closing": (
            "All authors have reviewed and approved the revised manuscript, and all "
            "funding and competing-interest declarations remain unchanged. We "
            "respectfully request reconsideration for publication in *Journal of "
            "Applied Ecosystem Biogeochemistry*."
        ),
        "sign_off": "Yours sincerely,",
        "signature": {
            "name": "Lin Wei",
            "on_behalf": "On behalf of all authors",
            "affiliation": "Department of Earth System Science, Horizon University",
            "address": "120 Meridian Avenue, Northbridge, NB 40210, Canada",
            "email": "l.wei@horizon-univ.example",
        },
    }


def sample_response_spec(png_path: Path, blue_theme: str = "modern") -> dict:
    return {
        "mode": "response_to_reviewers",
        "paper": "a4",
        "margins": "wide_sides",
        "blue_theme": blue_theme,
        "quote_size_pt": 9.0,
        "metadata": {"author": "Lin Wei", "title": "Response to Reviewer 1"},
        "title": "Point-by-Point Response to Reviewer #1",
        "manuscript_id": "JAEB-D-26-01482",
        "manuscript_title": "Subsoil root turnover accounts for nearly half of annual organic carbon inputs in temperate grasslands",
        "journal": "Journal of Applied Ecosystem Biogeochemistry",
        "revision_round": "Major Revision (Round 1)",
        "summary_of_major_changes": {
            "heading": "Summary of major changes",
            "caption": "Table R1. Overview of principal manuscript revisions and verified locations.",
            "headers": ["Theme", "Summary of revision", "Manuscript location"],
            "rows": [
                [
                    "Uncertainty bounds",
                    "Added site-clustered bootstrap 95% confidence intervals across 0–100 cm profiles.",
                    "Section 2.4, Lines 188–204",
                ],
                [
                    "Scope boundary",
                    "Bounded empirical interpretation to temperate mineral-soil grasslands.",
                    "Section 4.4, Lines 412–425",
                ],
            ],
            "col_widths_pct": [24, 52, 24],
            "note": "Line numbers correspond to the continuous line-numbered final clean revised manuscript.",
        },
        "sections": [
            {
                "heading": "Response to Reviewer #1",
                "page_break_before": False,
                "comments": [
                    {
                        "id": "Comment 1.1",
                        "comment": (
                            "It's unclear how within-site clustering affects subsoil "
                            "carbon input confidence intervals. Please report bootstrap "
                            "bounds and show the updated depth profile."
                        ),
                        "response": [
                            (
                                "We added 1,000-iteration block-bootstrap 95% confidence "
                                "intervals resampled at the site level (n = 42 sites) across "
                                "both depth layers. Mean annual fine-root carbon input was "
                                "178 g C m^{-2} yr^{-1} (95% CI: 156–201 g C m^{-2} yr^{-1}) "
                                "in 0–30 cm and 140 g C m^{-2} yr^{-1} (95% CI: 114–168 g C m^{-2} yr^{-1}) "
                                "in 30–100 cm. We updated Methods Section 2.4 (Lines 188–196), "
                                "Results Section 3.1 (Lines 240–248), and Figure 2."
                            )
                        ],
                        "quotes": [
                            {
                                "location": "Revised manuscript, Section 2.4, Lines 188–196",
                                "text": (
                                    "To account for within-site spatial dependence, we estimated "
                                    "95% confidence intervals for annual fine-root carbon input "
                                    "using 1,000 site-clustered bootstrap replicates across all 42 "
                                    "temperate grassland sites."
                                ),
                            }
                        ],
                        "tables": [
                            {
                                "caption": "Table R2. Depth-resolved annual fine-root carbon inputs across 42 temperate grassland sites.",
                                "headers": [
                                    "Depth interval",
                                    "Mean input (g C m^{-2} yr^{-1})",
                                    "Site-clustered 95% CI",
                                ],
                                "rows": [
                                    ["0–30 cm", "178", "156–201"],
                                    ["30–100 cm", "140", "114–168"],
                                ],
                                "col_widths_pct": [30, 38, 32],
                                "note": "Derived from 1,000 site-level block-bootstrap replicates.",
                            }
                        ],
                        "figures": [
                            {
                                "path": str(png_path),
                                "caption": "Figure R1. Updated depth profile of annual fine-root carbon inputs across 42 sites.",
                                "width_cm": 12.0,
                                "align": "center",
                            }
                        ],
                        "closing": "These additions make the site-level uncertainty structure explicit across the full 100 cm soil profile.",
                    }
                ],
            }
        ],
    }


# ---------------------------------------------------------------------------
# Test Suite
# ---------------------------------------------------------------------------

class TestCorrespondenceSkill(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.tmp_dir = Path(self._tmp.name)
        self.png_path = self.tmp_dir / "revised_fig_r1.png"
        self.png_path.write_bytes(make_valid_png(160, 80))

    def tearDown(self) -> None:
        self._tmp.cleanup()

    # 1. Schema CLI verification
    def test_01_print_schema_cli(self) -> None:
        for mode in ("initial_cover_letter", "revision_cover_letter", "response_to_reviewers", "all"):
            proc = subprocess.run(
                [sys.executable, "-B", str(SCRIPTS_DIR / "build_correspondence_docx.py"), "--print-schema", mode],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(proc.returncode, 0, msg=f"--print-schema {mode} failed: {proc.stderr}")
            parsed = json.loads(proc.stdout)
            self.assertIsInstance(parsed, dict)
            if mode != "all":
                self.assertEqual(parsed["mode"], mode)

    # 2. Clean build + audit == READY (FAIL=0, WARN=0) across ALL 3 modes
    def test_02_clean_build_and_audit_all_three_modes(self) -> None:
        # Mode 1: Initial Cover Letter
        init_docx = self.tmp_dir / "clean_initial.docx"
        builder.build_docx_from_spec(sample_initial_cl_spec(), init_docx)
        rep_init = auditor.audit_file(init_docx, mode="initial_cover_letter")
        self.assertEqual(rep_init["status"], "READY", msg=f"Initial CL not READY: {rep_init['findings']}")
        self.assertEqual(rep_init["fail_count"], 0)
        self.assertEqual(rep_init["warn_count"], 0)

        # Verify superscript vertAlign emitted cleanly
        with zipfile.ZipFile(init_docx, "r") as zf:
            doc_xml = zf.read("word/document.xml").decode("utf-8")
            self.assertIn('w:vertAlign w:val="superscript"', doc_xml)

        # Mode 1b: letter_compact paper profile
        init_lc_docx = self.tmp_dir / "clean_initial_letter_compact.docx"
        builder.build_docx_from_spec(
            sample_initial_cl_spec(), init_lc_docx, paper_override="letter_compact"
        )
        rep_lc = auditor.audit_file(init_lc_docx, mode="initial_cover_letter")
        self.assertEqual(rep_lc["status"], "READY", msg=f"Letter compact CL not READY: {rep_lc['findings']}")

        # Mode 2: Revision Cover Letter
        rev_docx = self.tmp_dir / "clean_revision.docx"
        builder.build_docx_from_spec(sample_revision_cl_spec(), rev_docx)
        rep_rev = auditor.audit_file(rev_docx, mode="revision_cover_letter")
        self.assertEqual(rep_rev["status"], "READY", msg=f"Revision CL not READY: {rep_rev['findings']}")
        self.assertEqual(rep_rev["fail_count"], 0)
        self.assertEqual(rep_rev["warn_count"], 0)

        # Mode 2b: Markdown-frontmatter input support
        rev_md_spec = self.tmp_dir / "rev_frontmatter.md"
        rev_md_spec.write_text(
            "\n".join(
                [
                    "---",
                    "mode: revision_cover_letter",
                    "paper: a4",
                    "manuscript_id: JAEB-D-26-01482",
                    "manuscript_title: Subsoil root turnover accounts for nearly half of annual organic carbon inputs in temperate grasslands",
                    "journal: Journal of Applied Ecosystem Biogeochemistry",
                    "salutation: Dear Prof. Lindholm,",
                    "sign_off: Yours sincerely,",
                    "signature:",
                    "  - Lin Wei",
                    "  - On behalf of all authors",
                    "  - Department of Earth System Science, Horizon University",
                    "  - E-mail: l.wei@horizon-univ.example",
                    "---",
                    "",
                    "Thank you for handling our manuscript and coordinating the peer-review evaluation. We submit our revised manuscript to *Journal of Applied Ecosystem Biogeochemistry* together with point-by-point responses addressing every comment across the main text, figures, tables, and Supplementary Information.",
                    "",
                    "We added site-clustered bootstrap 95% confidence intervals across all depth intervals, benchmarked five-fold spatial block cross-validation in Methods Section 2.4 and Supplementary Table S3, and bounded interpretation explicitly to temperate mineral-soil grasslands with 0–100 cm observations.",
                    "",
                    "All authors have reviewed and approved the revised manuscript, and all declarations remain unchanged. We respectfully request reconsideration for publication in *Journal of Applied Ecosystem Biogeochemistry*.",
                ]
            ),
            encoding="utf-8",
        )
        rev_from_md_docx = self.tmp_dir / "clean_revision_from_md.docx"
        proc_md = subprocess.run(
            [
                sys.executable,
                "-B",
                str(SCRIPTS_DIR / "build_correspondence_docx.py"),
                "--input",
                str(rev_md_spec),
                "--output",
                str(rev_from_md_docx),
            ],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(proc_md.returncode, 0, msg=proc_md.stdout + proc_md.stderr)
        rep_rev_md = auditor.audit_file(rev_from_md_docx, mode="revision_cover_letter")
        self.assertEqual(
            rep_rev_md["status"],
            "READY",
            msg=f"Revision CL from MD frontmatter not READY: {rep_rev_md['findings']}",
        )

        # Mode 3a: Response to Reviewers (modern #002FFE + three-line tables + embedded PNG + isolated)
        resp_docx = self.tmp_dir / "clean_response_modern.docx"
        builder.build_docx_from_spec(sample_response_spec(self.png_path, "modern"), resp_docx)
        rep_resp = auditor.audit_file(
            resp_docx,
            mode="response_to_reviewers",
            blue_theme="modern",
            isolated_reviewer=True,
            reviewer_num=1,
        )
        self.assertEqual(rep_resp["status"], "READY", msg=f"Modern Response not READY: {rep_resp['findings']}")
        self.assertEqual(rep_resp["fail_count"], 0)
        self.assertEqual(rep_resp["warn_count"], 0)
        self.assertEqual(rep_resp["metrics"]["tables"], 2)
        self.assertEqual(rep_resp["metrics"]["images"], 1)

        # Inspect OOXML internals of Response DOCX strictly
        with zipfile.ZipFile(resp_docx, "r") as zf:
            namelist = set(zf.namelist())
            for req in (
                "[Content_Types].xml",
                "_rels/.rels",
                "word/document.xml",
                "word/styles.xml",
                "word/settings.xml",
                "word/_rels/document.xml.rels",
                "word/media/image1.png",
            ):
                self.assertIn(req, namelist)
            self.assertNotIn("word/comments.xml", namelist)

            doc_root = ET.fromstring(zf.read("word/document.xml"))
            extent = doc_root.find(f".//{WP}extent")
            self.assertIsNotNone(extent)
            cx = int(extent.attrib["cx"])
            cy = int(extent.attrib["cy"])
            # PNG is 160x80 (exact 2:1 aspect ratio)
            self.assertAlmostEqual(cx / cy, 2.0, delta=0.005)

        # Mode 3b: Response to Reviewers (classic #0070C0)
        resp_classic_docx = self.tmp_dir / "clean_response_classic.docx"
        builder.build_docx_from_spec(sample_response_spec(self.png_path, "classic"), resp_classic_docx)
        rep_classic = auditor.audit_file(
            resp_classic_docx, mode="response_to_reviewers", blue_theme="classic"
        )
        self.assertEqual(rep_classic["status"], "READY", msg=f"Classic Response not READY: {rep_classic['findings']}")

        # Verify CLI subprocess execution + --json-out on clean Response
        json_out = self.tmp_dir / "audit_out.json"
        proc = subprocess.run(
            [
                sys.executable,
                "-B",
                str(SCRIPTS_DIR / "audit_correspondence.py"),
                "--mode",
                "response_to_reviewers",
                str(resp_docx),
                "--blue-theme",
                "modern",
                "--isolated-reviewer",
                "--json-out",
                str(json_out),
            ],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(proc.returncode, 0, msg=proc.stdout + proc.stderr)
        self.assertIn("STATUS: READY (FAIL=0, WARN=0)", proc.stdout)
        saved = json.loads(json_out.read_text(encoding="utf-8"))
        self.assertEqual(saved["status"], "READY")

    # 3. Verify synthetic_exemplar_bank.md JSON payloads build & audit READY
    def test_03_synthetic_exemplar_bank_payloads_audit_ready(self) -> None:
        bank_path = SKILL_ROOT / "references" / "synthetic_exemplar_bank.md"
        if not bank_path.exists():
            self.skipTest("references/synthetic_exemplar_bank.md not present yet")
        raw = bank_path.read_text(encoding="utf-8")
        json_blocks = re.findall(r"```json\s*\n(.*?)\n```", raw, flags=re.S)
        tested = 0
        for idx, blk in enumerate(json_blocks):
            obj = json.loads(blk)
            if not isinstance(obj, dict) or "mode" not in obj:
                continue
            out_docx = self.tmp_dir / f"exemplar_{idx}_{obj['mode']}.docx"
            builder.build_docx_from_spec(obj, out_docx)
            rep = auditor.audit_file(
                out_docx,
                mode=obj["mode"],
                blue_theme=obj.get("blue_theme", "modern"),
                isolated_reviewer=(obj["mode"] == "response_to_reviewers"),
            )
            self.assertEqual(
                rep["status"],
                "READY",
                msg=f"Exemplar #{idx} ({obj['mode']}) failed READY gate: {rep['findings']}",
            )
            tested += 1
        self.assertGreaterEqual(tested, 3, "Expected at least 3 full mode JSON payloads in synthetic_exemplar_bank.md")

    # 4. Defective OOXML detection (every major XML/typography/table/image defect)
    def test_04_ooxml_defect_detection(self) -> None:
        base_resp = self.tmp_dir / "base_resp.docx"
        builder.build_docx_from_spec(sample_response_spec(self.png_path, "modern"), base_resp)

        with zipfile.ZipFile(base_resp, "r") as zf:
            orig_doc = zf.read("word/document.xml").decode("utf-8")
            orig_settings = zf.read("word/settings.xml").decode("utf-8")

        # 4a. Stray Calibri & SimSun fonts
        bad_font_xml = orig_doc.replace('w:ascii="Times New Roman"', 'w:ascii="Calibri"', 1)
        bad_font_xml = bad_font_xml.replace('w:eastAsia="Times New Roman"', 'w:eastAsia="SimSun"', 1)
        bad_font_docx = mutate_docx_zip(base_resp, self.tmp_dir / "bad_font.docx", {"word/document.xml": bad_font_xml})
        rep = auditor.audit_file(bad_font_docx, mode="response_to_reviewers")
        codes = {f["code"] for f in rep["findings"]}
        self.assertIn("ooxml_non_times_font", codes)

        # 4b. Residual yellow highlight
        bad_hl_xml = orig_doc.replace(
            '<w:sz w:val="21"/>',
            '<w:sz w:val="21"/><w:highlight w:val="yellow"/>',
            1,
        )
        bad_hl_docx = mutate_docx_zip(base_resp, self.tmp_dir / "bad_hl.docx", {"word/document.xml": bad_hl_xml})
        rep = auditor.audit_file(bad_hl_docx, mode="response_to_reviewers")
        self.assertIn("ooxml_highlight", {f["code"] for f in rep["findings"]})

        # 4c. Leftover web-paste #EFEFEF paragraph shading
        bad_shd_xml = orig_doc.replace(
            "<w:widowControl/>",
            '<w:widowControl/><w:shd w:val="clear" w:color="auto" w:fill="EFEFEF"/>',
            1,
        )
        bad_shd_docx = mutate_docx_zip(base_resp, self.tmp_dir / "bad_shd.docx", {"word/document.xml": bad_shd_xml})
        rep = auditor.audit_file(bad_shd_docx, mode="response_to_reviewers")
        self.assertIn("ooxml_paragraph_shading", {f["code"] for f in rep["findings"]})

        # 4d. Tracking ON + residual <w:ins> + residual Word comment
        bad_settings = orig_settings.replace("</w:settings>", "<w:trackRevisions/></w:settings>")
        bad_rev_xml = orig_doc.replace(
            "</w:body>",
            '<w:p><w:ins w:id="1" w:author="Editor"><w:r><w:t>inserted</w:t></w:r></w:ins></w:p></w:body>',
        )
        comments_xml = (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            f'<w:comments xmlns:w="{W_NS}">'
            '<w:comment w:id="0" w:author="Tester"><w:p><w:r><w:t>leftover</w:t></w:r></w:p></w:comment>'
            "</w:comments>"
        )
        bad_track_docx = mutate_docx_zip(
            base_resp,
            self.tmp_dir / "bad_track.docx",
            replacements={"word/settings.xml": bad_settings, "word/document.xml": bad_rev_xml},
            additions={"word/comments.xml": comments_xml},
        )
        rep = auditor.audit_file(bad_track_docx, mode="response_to_reviewers")
        codes = {f["code"] for f in rep["findings"]}
        self.assertIn("ooxml_track_revisions_on", codes)
        self.assertIn("ooxml_residual_revisions", codes)
        self.assertIn("ooxml_residual_comments", codes)

        # 4e. Consecutive blank spacer paragraphs
        bad_blank_xml = orig_doc.replace("</w:body>", "<w:p/><w:p/><w:p/></w:body>")
        bad_blank_docx = mutate_docx_zip(base_resp, self.tmp_dir / "bad_blank.docx", {"word/document.xml": bad_blank_xml})
        rep = auditor.audit_file(bad_blank_docx, mode="response_to_reviewers")
        self.assertIn("ooxml_consecutive_blank_paragraphs", {f["code"] for f in rep["findings"]})

        # 4f. Defective table: vertical border + body horizontal border + cell shading
        bad_tbl_xml = orig_doc.replace(
            '<w:insideV w:val="none" w:sz="0" w:space="0" w:color="auto"/>',
            '<w:insideV w:val="single" w:sz="4" w:space="0" w:color="000000"/>',
            1,
        )
        bad_tbl_xml = bad_tbl_xml.replace(
            '<w:insideH w:val="none" w:sz="0" w:space="0" w:color="auto"/>',
            '<w:insideH w:val="single" w:sz="4" w:space="0" w:color="000000"/>',
            1,
        )
        bad_tbl_xml = bad_tbl_xml.replace(
            '<w:vAlign w:val="center"/>',
            '<w:shd w:val="clear" w:color="auto" w:fill="D9D9D9"/><w:vAlign w:val="center"/>',
            1,
        )
        bad_tbl_docx = mutate_docx_zip(base_resp, self.tmp_dir / "bad_tbl.docx", {"word/document.xml": bad_tbl_xml})
        rep = auditor.audit_file(bad_tbl_docx, mode="response_to_reviewers")
        codes = {f["code"] for f in rep["findings"]}
        self.assertIn("ooxml_table_vertical_border", codes)
        self.assertIn("ooxml_table_body_horizontal_border", codes)
        self.assertIn("ooxml_table_cell_shading", codes)

        # 4g. Unapproved red/raw-blue ink
        bad_col_xml = orig_doc.replace('w:color w:val="002FFE"', 'w:color w:val="FF0000"', 1)
        bad_col_docx = mutate_docx_zip(base_resp, self.tmp_dir / "bad_col.docx", {"word/document.xml": bad_col_xml})
        rep = auditor.audit_file(bad_col_docx, mode="response_to_reviewers")
        self.assertIn("ooxml_unapproved_color", {f["code"] for f in rep["findings"]})

        # 4h. Stretched / distorted image aspect ratio
        bad_img_xml = re.sub(
            r'(<wp:extent cx="\d+" cy=")(\d+)("/>)',
            lambda m: f"{m.group(1)}{int(m.group(2)) * 2}{m.group(3)}",
            orig_doc,
            count=1,
        )
        bad_img_docx = mutate_docx_zip(base_resp, self.tmp_dir / "bad_img.docx", {"word/document.xml": bad_img_xml})
        rep = auditor.audit_file(bad_img_docx, mode="response_to_reviewers")
        self.assertIn("ooxml_image_aspect_distorted", {f["code"] for f in rep["findings"]})

    # 5. Defective prose, stance, structure & privacy hygiene detection (.md & .docx)
    def test_05_prose_stance_hygiene_and_blindness_defects(self) -> None:
        # 5a. Defective isolated response (.md) combining every stance/hygiene/blindness flaw
        bad_resp_md = self.tmp_dir / "bad_response.md"
        bad_resp_md.write_text(
            "\n".join(
                [
                    "# Response to Reviewer #1",
                    "",
                    "**Comment 1.1:** Please clarify the soil carbon model and add a new five-year campaign.",
                    "",
                    "**Response:** We sincerely apologize for this oversight and are sorry that our draft was unclear. "
                    "Regrettably, we greatly improved the text after your very insightful comment, and your insightful comment "
                    "greatly improved our paper. This groundbreaking study fills a critical gap and represents a paradigm shift "
                    "as the first study with unprecedented scope. However, we couldn't run the new campaign due to limited time, "
                    "lack of funding, and because it is out of budget and too expensive; it's also why we don't change the protocol. "
                    "We updated soc_g_kg using OptionB under Model A and gate_v06 (comparing M0/M1 in v04) at Lines 120-135. "
                    "As Reviewer 2 and the other reviewer noted in R2.1, another referee also asked for this. "
                    "See [VERIFY: final line number] and TBD before submission.",
                ]
            ),
            encoding="utf-8",
        )
        rep = auditor.audit_file(
            bad_resp_md,
            mode="response_to_reviewers",
            isolated_reviewer=True,
            reviewer_num=1,
        )
        codes = {f["code"] for f in rep["findings"]}
        expected_codes = {
            "banned_groveling_apology",
            "banned_flattery_spam",
            "banned_ai_hype",
            "banned_non_scientific_excuse",
            "banned_contractions",
            "banned_internal_codes",
            "unresolved_placeholder",
            "cross_reviewer_leakage",
            "ascii_hyphen_in_range",
        }
        for code in expected_codes:
            self.assertIn(code, codes, msg=f"Auditor failed to detect '{code}'. Got: {codes}")
        self.assertEqual(rep["status"], "FAIL")

        # 5b. Defective Initial Cover Letter missing mandatory declarations + journal flattery + local path
        bad_init_md = self.tmp_dir / "bad_initial.md"
        bad_init_md.write_text(
            "\n".join(
                [
                    "14 October 2026",
                    "",
                    "Dear Editor,",
                    "",
                    'We submit our article titled "Root carbon inputs in temperate grasslands" to your prestigious journal. '
                    "We used data stored in C:\\Users\\ExampleUser\\Desktop\\roots.csv and analyzed 42 sites over 2005-2024. "
                    "Our findings show that subsoil roots contribute 44% of annual input (140 g C m⁻² yr⁻¹). "
                    "This work provides useful context for regional carbon modeling and watershed planning across temperate zones "
                    "and examines depth patterns across 0-30 cm and 30-100 cm horizons in detail across multiple climates. "
                    "Additional context on field coring, sampling intervals, and site distribution is included in the methods "
                    "and supplementary material to assist editorial triage and referee evaluation of this submission.",
                    "",
                    "Sincerely,",
                    "Lin Wei (Corresponding author)",
                    "E-mail: l.wei@horizon-univ.example",
                ]
            ),
            encoding="utf-8",
        )
        rep_init = auditor.audit_file(bad_init_md, mode="initial_cover_letter")
        init_codes = {f["code"] for f in rep_init["findings"]}
        for code in (
            "missing_originality_declaration",
            "missing_exclusivity_declaration",
            "missing_coauthor_approval",
            "banned_journal_flattery",
            "local_path_leak",
            "ascii_hyphen_in_range",
        ):
            self.assertIn(code, init_codes, msg=f"Initial CL auditor missed '{code}'. Got: {init_codes}")

        # 5c. Defective Revision Cover Letter missing Manuscript ID + dangling attached below
        bad_rev_md = self.tmp_dir / "bad_revision.md"
        bad_rev_md.write_text(
            "\n".join(
                [
                    "Dear Editor,",
                    "",
                    "Thank you for handling our manuscript. We have revised the paper carefully across all sections, "
                    "updated the figures and supplementary tables, and confirmed all units and references. "
                    "Here we enclose: 1) revised manuscript; 2) tracked manuscript; 3) point-by-point responses (attached below). "
                    "All authors approve the revision and our declarations remain unchanged. "
                    "We respectfully request reconsideration for publication in your journal.",
                    "",
                    "Yours sincerely,",
                    "Lin Wei",
                ]
            ),
            encoding="utf-8",
        )
        rep_rev = auditor.audit_file(bad_rev_md, mode="revision_cover_letter")
        rev_codes = {f["code"] for f in rep_rev["findings"]}
        self.assertIn("missing_manuscript_id", rev_codes)
        self.assertIn("dangling_attached_below", rev_codes)

    # 6. Verify SKILL.md YAML frontmatter and all ./relative links
    def test_06_skill_md_frontmatter_and_relative_links(self) -> None:
        skill_md = SKILL_ROOT / "SKILL.md"
        self.assertTrue(skill_md.exists(), f"Missing SKILL.md at {skill_md}")
        content = skill_md.read_text(encoding="utf-8")

        m_fm = re.match(r"^---\s*\n(.*?)\n---\s*\n", content, flags=re.S)
        self.assertIsNotNone(m_fm, "SKILL.md is missing valid YAML frontmatter delimited by ---")
        fm = m_fm.group(1)
        self.assertRegex(fm, r"(?m)^name:\s*bopeng-coverletter-and-response\s*$")
        self.assertRegex(fm, r"(?m)^description:\s*\S+")

        # Verify every ./relative markdown link in SKILL.md resolves to an existing file
        links = re.findall(r"\[[^\]]+\]\((\./[^)#\s]+)\)", content)
        self.assertGreater(len(links), 0, "Expected ./relative links in SKILL.md")
        for rel in links:
            target = (SKILL_ROOT / rel).resolve()
            self.assertTrue(target.exists(), f"Broken relative link in SKILL.md: {rel} -> {target}")

        # Also check README.md ./relative links if present
        readme_md = SKILL_ROOT / "README.md"
        if readme_md.exists():
            r_links = re.findall(r"\[[^\]]+\]\((\./[^)#\s]+)\)", readme_md.read_text(encoding="utf-8"))
            for rel in r_links:
                target = (SKILL_ROOT / rel).resolve()
                self.assertTrue(target.exists(), f"Broken relative link in README.md: {rel} -> {target}")

    # 7. QA regression suite (strict OOXML tblPr order, blocks-only Response label, closing_line, 3-seg ID, hygiene)
    def test_07_qa_regression_gates(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            resp_spec = {
                "mode": "response_to_reviewers",
                "title": "Point-by-Point Response to Reviewers",
                "manuscript_id": "JGBP-25-11408",
                "manuscript_title": "Synthetic catchment carbon fluxes",
                "journal": "Regional Ecosystem Dynamics",
                "revision_round": "Major Revision (Round 1)",
                "sections": [
                    {
                        "heading": "Response to Reviewer #1",
                        "comments": [
                            {
                                "id": "Comment 1",
                                "comment": "Please clarify the flux aggregation steps and show the summary table.",
                                "blocks": [
                                    {
                                        "type": "bullet",
                                        "text": "1) We harmonized daily chamber records across all 16 stations and updated Table 1 (Revised manuscript, Lines 110–118).",
                                    },
                                    {
                                        "type": "quote",
                                        "location": "Revised manuscript, Section 2.3, Lines 110–118",
                                        "text": "Daily chamber observations were aggregated to seasonal means across all 16 stations using area-weighted bootstrapping.",
                                    },
                                    {
                                        "type": "table",
                                        "caption": "Table R1. Flux summary.",
                                        "headers": ["Zone", "Mean"],
                                        "rows": [["North", "12.4"], ["South", "18.1"]],
                                    },
                                    {
                                        "type": "figure",
                                        "path": str(self.png_path),
                                        "caption": "Figure R1. Revised diagnostic plot.",
                                    },
                                ],
                            }
                        ],
                    }
                ],
                "closing_line": "Yours sincerely,",
                "signature": ["Lin Wei", "Department of Earth Science", "E-mail: l.wei@example.org"],
            }
            resp_docx = tmp / "qa_reg_resp.docx"
            builder.build_response_to_reviewers(resp_spec, resp_docx)

            # Strict ISO/IEC 29500-1 <w:tblPr> child order: tblLayout BEFORE tblCellMar
            w_ns = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
            with zipfile.ZipFile(resp_docx) as zf:
                doc_xml = ET.fromstring(zf.read("word/document.xml"))
            tbl_pr = doc_xml.find(f".//{w_ns}tblPr")
            self.assertIsNotNone(tbl_pr)
            children = [el.tag.split("}")[-1] for el in list(tbl_pr)]
            self.assertLess(children.index("tblLayout"), children.index("tblCellMar"), f"Invalid tblPr order: {children}")
            cnvpr_names = [el.attrib.get("name") for el in doc_xml.iter() if el.tag.endswith("}cNvPr") and el.attrib.get("name")]
            self.assertIn("image1.png", cnvpr_names)

            rep_resp = auditor.audit_file(resp_docx, "response_to_reviewers", isolated_reviewer=True, reviewer_num=1)
            self.assertEqual(rep_resp["status"], "READY", rep_resp["findings"])

            # Worked Example 3B (3-segment MS ID JGBP-25-11408) with --revision-tier resubmission
            rev_md = (SKILL_ROOT / "references" / "revision_cover_letter_guide.md").read_text(encoding="utf-8")
            s_idx = rev_md.index("### Example 3B")
            e_idx = rev_md.index("### Example 3C")
            ex3b_lines = [
                ln[2:] if ln.startswith("> ") else ("" if ln == ">" else ln)
                for ln in rev_md[s_idx:e_idx].splitlines()
                if ln.startswith(">")
            ]
            ex3b_file = tmp / "ex3b.md"
            ex3b_file.write_text("\n".join(ex3b_lines), encoding="utf-8")
            rep_3b = auditor.audit_file(ex3b_file, "revision_cover_letter", revision_tier="resubmission")
            self.assertEqual(rep_3b["status"], "READY", rep_3b["findings"])

            # US Letter in revision_cover_letter triggers WARN
            rev_spec = sample_revision_cl_spec()
            rev_spec["paper"] = "letter"
            rev_letter = tmp / "qa_rev_letter.docx"
            builder.build_revision_cover_letter(rev_spec, rev_letter)
            rep_letter = auditor.audit_file(rev_letter, "revision_cover_letter")
            self.assertIn("ooxml_letter_paper_in_a4_mode", {f["code"] for f in rep_letter["findings"]})

            # Hygiene rules: em dash, point-to-point, Tel: no space, stacked hedges
            bad_hyg = tmp / "bad_hyg.md"
            bad_hyg.write_text(
                "Re: Revision of Manuscript JGBP-25-11408\n\nDear Editor,\n\n"
                "We submit our revised manuscript — with a point-to-point response — which may potentially improve clarity. "
                + ("We revised the data tables and updated statistical validation across all monitoring stations. " * 10)
                + "\n\nYours sincerely,\nLin Wei\nE-mail: l.wei@example.org\nTel:+1-555-0100\n",
                encoding="utf-8",
            )
            rep_hyg = auditor.audit_file(bad_hyg, "revision_cover_letter")
            hcodes = {f["code"] for f in rep_hyg["findings"]}
            for expected in ("em_dash_in_prose", "point_to_point_typo", "tel_missing_space", "stacked_hedges"):
                self.assertIn(expected, hcodes)

    # 8. Continuous line-number mapping, strict verbatim matching, ellipsis, SI guard, and JSON backfill
    def test_08_line_mapper_and_backfill(self) -> None:
        tsv_lines = [
            "line_no\tpage_no\tpara_id\tkind\ttext",
            "10\t1\t3\tbody\tAcross all 42 monitored catchments, mean spring nitrate export was 12.1 ± 1.9 kg N ha-1,",
            "11\t1\t3\tbody\taccounting for 61% of annual nitrogen loss (Table 2). Cropland-dominated basins exported",
            "12\t1\t3\tbody\t2.4 times more nitrate during snowmelt than forested reference basins.",
            "13\t1\t4\tbody\tModel transferability to unsampled basins was evaluated using five-fold spatial block cross-",
            "14\t1\t4\tbody\tvalidation grouped by 50 km hydro-",
            "15\t1\t4\tbody\tlogical clusters alongside random ten-fold validation. Random cross-validation achieved",
            "16\t1\t4\tbody\tR2 = 0.71 (RMSE = 1.9 kg N ha-1), whereas spatial block cross-validation achieved R2 = 0.54.",
            "17\t1\t5\tbody\tClimate predictors were averaged over 2005–2020 to match the stream-chemistry record.",
            "18\t1\t6\tbody\tSoil drainage class was held static across the 16-year monitoring window.",
            "19\t1\t7\tbody\tDuplicate sentence for ambiguity testing appears verbatim here.",
            "20\t1\t8\tbody\tDuplicate sentence for ambiguity testing appears verbatim here.",
            "0\t1\t9\ttable\tTable cell only text: 0–30 cm mean carbon input 178 g C m-2 yr-1.",
            "0\t1\t10\tsuppressed\tSuppressed line heading outside numbered manuscript flow.",
        ]
        tsv_path = self.tmp_dir / "manuscript_lines.tsv"
        tsv_path.write_text("\n".join(tsv_lines) + "\n", encoding="utf-8")

        records, map_warns = line_mapper.load_line_map(tsv_path)
        self.assertEqual(map_warns, [])
        corpus = line_mapper.LineCorpus(records)

        # 8a. Clean backfill + inline prose/table sync + blocks quote + SI skip + round-trip DOCX READY
        draft_resp = {
            "mode": "response_to_reviewers",
            "paper": "a4",
            "title": "Point-by-Point Response to Reviewer #1",
            "manuscript_id": "JCBG-D-26-00412",
            "manuscript_title": "Snowmelt partitioning accounts for interannual nitrate export across temperate agricultural catchments",
            "journal": "Journal of Catchment Biogeochemistry",
            "revision_round": "Major Revision (Round 1)",
            "summary_of_major_changes": {
                "heading": "Summary of major changes",
                "caption": "Table R1. Overview of verified revisions.",
                "headers": ["Change", "Location"],
                "rows": [
                    ["Spring flux total", "Results Section 3.1, Lines 910–912"],
                    ["Spatial block CV", "Methods Section 2.4, Lines 913–916"],
                ],
            },
            "sections": [
                {
                    "heading": "Response to Reviewer #1",
                    "comments": [
                        {
                            "id": "Comment 1",
                            "comment": "Please verify spring nitrate export and spatial block cross-validation lines.",
                            "response": [
                                "We verified the spring nitrate total in Results Section 3.1 (Lines 910–912) and "
                                "added 50 km spatial block cross-validation in Methods Section 2.4 (Lines 913–916). "
                                "All numerical metrics across the 42 monitored catchments remain aligned with Table 2."
                            ],
                            "quotes": [
                                {
                                    "location": "Revised manuscript, Section 3.1, Lines 910–912",
                                    "text": (
                                        "Across all 42 monitored catchments, mean spring nitrate export was "
                                        "12.1 ± 1.9 kg N ha^{-1}, accounting for 61% of annual nitrogen loss (Table 2). "
                                        "Cropland-dominated basins exported 2.4 times more nitrate during snowmelt than "
                                        "forested reference basins."
                                    ),
                                },
                                {
                                    "location": "Revised manuscript, Section 2.4, Lines 913–916",
                                    "text": (
                                        "Model transferability to unsampled basins was evaluated using five-fold "
                                        "spatial block cross-validation grouped by 50 km hydrological clusters "
                                        "[...] whereas spatial block cross-validation achieved R² = 0.54."
                                    ),
                                },
                                {
                                    "location": "Supplementary Information, Section S2.1:",
                                    "text": "Additional watershed calibration diagnostics are provided in Table S3.",
                                },
                            ],
                            "blocks": [
                                {
                                    "type": "quote",
                                    "label": "Revised manuscript, Section 2.2, [VERIFY: exact line number]",
                                    "text": "Climate predictors were averaged over 2005–2020 to match the stream-chemistry record.",
                                }
                            ],
                            "closing": "All line locations and verbatim quotations match the final clean manuscript.",
                        }
                    ],
                }
            ],
        }
        draft_json = self.tmp_dir / "resp_draft.json"
        draft_json.write_text(json.dumps(draft_resp, ensure_ascii=False, indent=2), encoding="utf-8")

        # Refusal to overwrite input JSON in place
        proc_overwrite = subprocess.run(
            [
                sys.executable,
                "-B",
                str(SCRIPTS_DIR / "map_manuscript_lines.py"),
                "--response-json",
                str(draft_json),
                "--line-map",
                str(tsv_path),
                "--out-json",
                str(draft_json),
            ],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertNotEqual(proc_overwrite.returncode, 0)

        # --check-only fails on stale/placeholder locations
        proc_stale = subprocess.run(
            [
                sys.executable,
                "-B",
                str(SCRIPTS_DIR / "map_manuscript_lines.py"),
                "--response-json",
                str(draft_json),
                "--line-map",
                str(tsv_path),
                "--check-only",
            ],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(proc_stale.returncode, 1)
        self.assertIn("STALE_LOCATION", proc_stale.stdout)

        # Write verified backfilled JSON
        verified_json = self.tmp_dir / "resp_verified.json"
        proc_write = subprocess.run(
            [
                sys.executable,
                "-B",
                str(SCRIPTS_DIR / "map_manuscript_lines.py"),
                "--response-json",
                str(draft_json),
                "--line-map",
                str(tsv_path),
                "--out-json",
                str(verified_json),
            ],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(proc_write.returncode, 0, msg=proc_write.stdout + proc_write.stderr)
        backfilled = json.loads(verified_json.read_text(encoding="utf-8"))
        c1 = backfilled["sections"][0]["comments"][0]
        self.assertEqual(c1["quotes"][0]["location"], "Revised manuscript, Section 3.1, Lines 10–12")
        self.assertEqual(c1["quotes"][1]["location"], "Revised manuscript, Section 2.4, Lines 13–16")
        self.assertEqual(c1["quotes"][2]["location"], "Supplementary Information, Section S2.1:")
        self.assertEqual(c1["blocks"][0]["label"], "Revised manuscript, Section 2.2, Line 17")
        self.assertIn("Lines 10–12", c1["response"][0])
        self.assertIn("Lines 13–16", c1["response"][0])
        self.assertEqual(backfilled["summary_of_major_changes"]["rows"][0][1], "Results Section 3.1, Lines 10–12")
        self.assertEqual(backfilled["summary_of_major_changes"]["rows"][1][1], "Methods Section 2.4, Lines 13–16")

        # --check-only passes (exit 0) on backfilled JSON
        proc_ok = subprocess.run(
            [
                sys.executable,
                "-B",
                str(SCRIPTS_DIR / "map_manuscript_lines.py"),
                "--response-json",
                str(verified_json),
                "--line-map",
                str(tsv_path),
                "--check-only",
            ],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(proc_ok.returncode, 0, msg=proc_ok.stdout + proc_ok.stderr)

        # Full round-trip: build DOCX and audit READY (FAIL=0, WARN=0)
        out_docx = self.tmp_dir / "resp_backfilled.docx"
        builder.build_docx_from_spec(backfilled, out_docx)
        rep = auditor.audit_file(out_docx, "response_to_reviewers", isolated_reviewer=True, reviewer_num=1)
        self.assertEqual(rep["status"], "READY", msg=rep["findings"])

        # 8b. Strict defect detection: NOT_FOUND (first-diff), unbracketed ..., short ellipsis, >2 para ellipsis, AMBIGUOUS, NOT_LINE_NUMBERED, SI_LINE_NUMBER_FORBIDDEN
        m_diff = corpus.match_quote("Climate predictors were averaged over 2005–2021 to match the stream-chemistry record.")
        self.assertEqual(m_diff["status"], "NOT_FOUND")
        self.assertIn("First mismatch at char", m_diff["detail"])

        m_raw_dots = corpus.match_quote(
            "Model transferability to unsampled basins was evaluated ... whereas spatial block cross-validation achieved R² = 0.54."
        )
        self.assertEqual(m_raw_dots["status"], "NOT_FOUND")

        m_short_ell = corpus.match_quote("Climate predictors [...] stream-chemistry record.")
        self.assertEqual(m_short_ell["status"], "INVALID_ELLIPSIS")

        m_wide_ell = corpus.match_quote(
            "Across all 42 monitored catchments, mean spring nitrate export [...] Soil drainage class was held static across the 16-year monitoring window."
        )
        self.assertEqual(m_wide_ell["status"], "INVALID_ELLIPSIS")

        m_amb = corpus.match_quote("Duplicate sentence for ambiguity testing appears verbatim here.")
        self.assertEqual(m_amb["status"], "AMBIGUOUS")

        m_tbl = corpus.match_quote("Table cell only text: 0–30 cm mean carbon input 178 g C m^{-2} yr^{-1}.")
        self.assertEqual(m_tbl["status"], "NOT_LINE_NUMBERED")

        si_bad_payload = {
            "sections": [
                {
                    "heading": "Response to Reviewer #1",
                    "comments": [
                        {
                            "id": "Comment 2",
                            "quotes": [
                                {
                                    "location": "Supplementary Information, Section S2.1, Lines 10–12",
                                    "text": "Any supplementary wording.",
                                }
                            ],
                        }
                    ],
                }
            ]
        }
        _, si_rep = line_mapper.process_response_payload(si_bad_payload, corpus, write_updates=False)
        self.assertEqual(si_rep["status"], "FAIL")
        self.assertEqual(si_rep["quotes"][0]["status"], "SI_LINE_NUMBER_FORBIDDEN")

        # 8c. Plain numbered-line text fallback
        plain_map = self.tmp_dir / "plain_lines.txt"
        plain_map.write_text(
            "1: First line of the clean revised manuscript.\n"
            "2: Second line reporting 318 ± 46 g C m⁻² yr⁻¹ across 42 sites.\n",
            encoding="utf-8",
        )
        p_recs, p_warns = line_mapper.load_line_map(plain_map)
        self.assertEqual(p_warns, [])
        p_corpus = line_mapper.LineCorpus(p_recs)
        p_hit = p_corpus.match_quote("Second line reporting 318 ± 46 g C m^{-2} yr^{-1} across 42 sites.")
        self.assertEqual(p_hit["status"], "EXACT")
        self.assertEqual((p_hit["start_line"], p_hit["end_line"]), (2, 2))

    # 9. Verify real preprint servers and reference managers do not trigger camelCase false positives
    def test_09_camel_preprint_whitelist(self) -> None:
        spec = sample_initial_cl_spec()
        spec["declarations"] = (
            "This manuscript has not been published in a peer-reviewed journal and is not under "
            "consideration elsewhere. Earlier versions or bibliographic metadata checks referenced "
            "arXiv, bioRxiv, medRxiv, EarthArXiv, ChemRxiv, EcoEvoRxiv, SocArXiv, PsyArXiv, "
            "ResearchSquare, EndNote, and NoteExpress cleanly. All authors have reviewed and approved "
            "the final version and agree to its submission, and the authors declare no competing interests."
        )
        out_docx = self.tmp_dir / "whitelist_init.docx"
        builder.build_docx_from_spec(spec, out_docx)
        rep = auditor.audit_file(out_docx, mode="initial_cover_letter")
        self.assertEqual(rep["status"], "READY", msg=f"Preprint/ref-manager whitelist failed: {rep['findings']}")

    # 10. Regression suite covering hard bugs & edge cases caught during peer code review
    def test_10_claude_review_regressions(self) -> None:
        tsv_lines = [
            "line_no\tpage_no\tpara_id\tkind\ttext",
            # Word Chr(30) non-breaking hyphen + uppercase compound Penman-\nMonteith + en-dash break 1.9–\n2.4
            "1\t1\t1\tbody\tPotential evapotranspiration was computed via the CO\x1efree Penman-",
            "2\t1\t1\tbody\tMonteith formulation across elevation gradients ranging from 1.9–",
            "3\t1\t1\tbody\t2.4 km above sea level in alpine basins.",
            # Intervening blank & table row between body para 1 and body para 4 (should still count as 2 adjacent body paras!)
            "4\t1\t2\tmedia_or_blank\t",
            "0\t1\t3\ttable\tElevation band | Mean ET | SE",
            # Body para 4: unbroken opening, then wrapped cross-\nvalidation + soft-broken hydro-\nlogical in segment 2
            "5\t1\t4\tbody\tAnnual carbon export varied strongly across managed basins with dense tile drainage.",
            "6\t1\t4\tbody\tModel transferability was tested via five-fold spatial block cross-",
            "7\t1\t4\tbody\tvalidation across 50 km hydro-",
            "8\t1\t4\tbody\tlogical clusters with stable seasonal residuals.",
            # Ambiguous duplicate: copy 1 unbroken, copy 2 wrapped across cross-\nvalidation
            "9\t1\t5\tbody\tRepeated spatial cross-validation check confirmed stable accuracy.",
            "10\t1\t6\tbody\tRepeated spatial cross-",
            "11\t1\t6\tbody\tvalidation check confirmed stable accuracy.",
        ]
        tsv_path = self.tmp_dir / "reg_lines.tsv"
        tsv_path.write_text("\n".join(tsv_lines) + "\n", encoding="utf-8")
        records, warns = line_mapper.load_line_map(tsv_path)
        self.assertEqual(warns, [])
        corpus = line_mapper.LineCorpus(records)

        # 10a. Chr(30), Penman-\nMonteith, and 1.9–\n2.4 all match EXACT across Lines 1–3
        m1 = corpus.match_quote(
            "Potential evapotranspiration was computed via the CO-free Penman-Monteith "
            "formulation across elevation gradients ranging from 1.9–2.4 km above sea level in alpine basins."
        )
        self.assertEqual(m1["status"], "EXACT", msg=m1)
        self.assertEqual((m1["start_line"], m1["end_line"]), (1, 3))

        # 10b. Ellipsis where seg 1 is unbroken and seg 2 crosses BOTH cross-\nvalidation AND hydro-\nlogical
        m2 = corpus.match_quote(
            "Annual carbon export varied strongly across managed basins with dense tile drainage. "
            "[...] Model transferability was tested via five-fold spatial block cross-validation "
            "across 50 km hydrological clusters with stable seasonal residuals."
        )
        self.assertEqual(m2["status"], "ELLIPSIS_OK", msg=m2)
        self.assertEqual((m2["start_line"], m2["end_line"]), (5, 8))

        # 10c. Intervening blank & table row do NOT falsely fail 2-adjacent-body-paragraph ellipsis
        m3 = corpus.match_quote(
            "Potential evapotranspiration was computed via the CO-free Penman-Monteith formulation "
            "[...] Annual carbon export varied strongly across managed basins with dense tile drainage."
        )
        self.assertEqual(m3["status"], "ELLIPSIS_OK", msg=m3)
        self.assertEqual((m3["start_line"], m3["end_line"]), (1, 5))

        # 10d. Duplicate where copy 1 is unbroken and copy 2 crosses hyphenated line break -> AMBIGUOUS
        m4 = corpus.match_quote("Repeated spatial cross-validation check confirmed stable accuracy.")
        self.assertEqual(m4["status"], "AMBIGUOUS", msg=m4)
        self.assertEqual(len(m4["matches"]), 2)

        # 10e. --check-only catches out-of-range inline ref & ASCII hyphen inline ref; lowercase 'lines' syncs; 'Lines 1 and 3' preserved
        payload_bad_inline = {
            "summary_of_major_changes": {
                "rows": [["ET method", "Section 2.1, Lines 1-3 and Lines 999–1005"]]
            },
            "sections": [
                {
                    "heading": "Response to Reviewer #1",
                    "comments": [
                        {
                            "id": "Comment 1",
                            "response": ["See lines 1–3 and compare Lines 1 and 3 for details."],
                            "quotes": [
                                {
                                    "location": "Revised manuscript, Section 2.1, Lines 1–3",
                                    "text": (
                                        "Potential evapotranspiration was computed via the CO-free Penman-Monteith "
                                        "formulation across elevation gradients ranging from 1.9–2.4 km above sea level in alpine basins."
                                    ),
                                }
                            ],
                        }
                    ],
                }
            ],
        }
        _, rep_bad = line_mapper.process_response_payload(payload_bad_inline, corpus, write_updates=False)
        self.assertEqual(rep_bad["status"], "FAIL")
        inf_codes = {x["code"] for x in rep_bad["inline_failures"]}
        self.assertIn("ASCII_HYPHEN_INLINE_REF", inf_codes)
        self.assertIn("OUT_OF_RANGE_INLINE_REF", inf_codes)

        # Lowercase 'lines 50–52' syncs to 'Lines 1–3', while 'Lines 1 and 3' stays untouched
        payload_sync = {
            "sections": [
                {
                    "heading": "Response to Reviewer #1",
                    "comments": [
                        {
                            "id": "Comment 1",
                            "response": ["Updated at lines 50–52; compare Lines 1 and 3 directly."],
                            "quotes": [
                                {
                                    "location": "Revised manuscript, Section 2.1, Lines 50–52",
                                    "text": (
                                        "Potential evapotranspiration was computed via the CO-free Penman-Monteith "
                                        "formulation across elevation gradients ranging from 1.9–2.4 km above sea level in alpine basins."
                                    ),
                                }
                            ],
                        }
                    ],
                }
            ],
        }
        updated_sync, rep_sync = line_mapper.process_response_payload(payload_sync, corpus, write_updates=True)
        self.assertEqual(rep_sync["status"], "READY", msg=rep_sync)
        self.assertEqual(
            updated_sync["sections"][0]["comments"][0]["response"][0],
            "Updated at Lines 1–3; compare Lines 1 and 3 directly.",
        )

        # 10f. Overwrite guards: --report-json == --response-json refused; existing --out-json refused without --force
        in_json = self.tmp_dir / "in_guard.json"
        in_json.write_text(json.dumps(payload_sync, ensure_ascii=False), encoding="utf-8")
        out_existing = self.tmp_dir / "existing_out.json"
        out_existing.write_text("{}", encoding="utf-8")

        proc_rep_guard = subprocess.run(
            [
                sys.executable, "-B", str(SCRIPTS_DIR / "map_manuscript_lines.py"),
                "--response-json", str(in_json),
                "--line-map", str(tsv_path),
                "--report-json", str(in_json),
            ],
            capture_output=True, text=True, check=False,
        )
        self.assertNotEqual(proc_rep_guard.returncode, 0)

        proc_exist_guard = subprocess.run(
            [
                sys.executable, "-B", str(SCRIPTS_DIR / "map_manuscript_lines.py"),
                "--response-json", str(in_json),
                "--line-map", str(tsv_path),
                "--out-json", str(out_existing),
            ],
            capture_output=True, text=True, check=False,
        )
        self.assertNotEqual(proc_exist_guard.returncode, 0)

        proc_force_ok = subprocess.run(
            [
                sys.executable, "-B", str(SCRIPTS_DIR / "map_manuscript_lines.py"),
                "--response-json", str(in_json),
                "--line-map", str(tsv_path),
                "--out-json", str(out_existing),
                "--force",
            ],
            capture_output=True, text=True, check=False,
        )
        self.assertEqual(proc_force_ok.returncode, 0, msg=proc_force_ok.stdout + proc_force_ok.stderr)


if __name__ == "__main__":
    unittest.main(verbosity=2)
