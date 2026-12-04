---
name: bopeng-coverletter-and-response
description: >-
  End-to-end academic journal correspondence and submission-grade Word (.docx)
  production skill covering Initial Submission Cover Letters, Revision Cover
  Letters (Tier 1 concise minor, Tier 2 substantive major, Tier 3 resubmission,
  transfer, and appeal), and evidence-rich Point-by-Point Responses to Reviewers
  (isolated per-reviewer or combined single Word document). Pairs authentic
  Times New Roman typography and high-contrast black/blue response formatting
  (#000000 Bold comments, #002FFE modern or #0070C0 classic author blue prose
  and italic verbatim manuscript quotations, 1.0 pt / 0.75 pt three-line tables,
  aspect-locked inline figures, zero highlights/comments/tracked changes) with
  4-tier pre-draft triage, calm evidence-backed pushback, automated Word
  continuous line-number mapping and JSON backfill, and zero-dependency Python
  OOXML builder and auditor scripts. Use whenever drafting, revising, formatting,
  or auditing a journal Cover Letter, Initial Submission Cover Letter, Revision
  Cover Letter, Point-by-Point Response to Reviewers, or Rebuttal (初投信、
  投稿信、返修信、返修Cover Letter、审稿意见回复信、逐点回复、大修回复、
  小修回复、蓝黑Word返修信、重投信、转投信、申诉信).
---

# BoPeng Cover Letter & Point-by-Point Response to Reviewers (V1.1)

This skill produces submission-ready journal correspondence across the full editorial lifecycle: **Initial Submission Cover Letters**, **Revision Cover Letters** (minor, major, resubmission, transfer, and appeal), and **Point-by-Point Responses to Reviewers**. It unites authentic academic Word typography, calibrated non-groveling scientific stance, automated continuous Word line-number verification, and zero-dependency Python OOXML generation and auditing.

Core rule: **Every claim traces to frozen manuscript evidence, every reviewer comment stays 100% verbatim, every main-manuscript quotation and its `Lines X–Y` anchor is verified against the final clean manuscript render (SI excerpts are checked to ensure no main-text line numbers are attached and skipped from main-text line matching), every Word file builds fresh from structured JSON with zero formatting residue, and every deliverable passes automated OOXML plus stance auditing before release.**

*(Scope note: V1.1 generates fresh, clean `.docx` files from structured JSON; injecting content into an existing institutional Word letterhead or pre-styled `.docx` template is not yet supported and is planned for V1.2.)*

---

## 1. Mode Router, Reference Map & Bundled Scripts

Identify the exact correspondence mode first, then load the required reference manuals before drafting or generating `.docx` files.

| Workflow Mode | CLI `--mode` Value | Sub-Modes & Use Cases | Required Reference Manuals |
|---|---|---|---|
| **Initial Cover Letter** | `initial_cover_letter` | New journal submission (Elsevier, Wiley, Springer, AGU, Nature Portfolio); strict 1-page, 6-part structure (`320–430` words). | [initial_cover_letter_guide.md](./references/initial_cover_letter_guide.md)<br>[typography_and_layout_spec.md](./references/typography_and_layout_spec.md)<br>[synthetic_exemplar_bank.md](./references/synthetic_exemplar_bank.md) |
| **Revision Cover Letter** | `revision_cover_letter` | **Tier 1** concise minor (`150–220w`, pass `120–250w`); **Tier 2** substantive major (`260–380w`, pass `220–450w`); **Tier 3** resubmission (`3A`), transfer (`3B`), or formal appeal (`3C`) (`280–450w`, `1–1.5` p). | [revision_cover_letter_guide.md](./references/revision_cover_letter_guide.md)<br>[typography_and_layout_spec.md](./references/typography_and_layout_spec.md)<br>[synthetic_exemplar_bank.md](./references/synthetic_exemplar_bank.md) |
| **Response to Reviewers** | `response_to_reviewers` | **Isolated Per-Reviewer** standalone files (`--isolated-reviewer`, default for mutually blind portals) or **Combined Single Word File** (optional cover note + `Summary of Major Changes` three-line table + page-broken reviewer sections). | [response_to_reviewers_guide.md](./references/response_to_reviewers_guide.md)<br>[typography_and_layout_spec.md](./references/typography_and_layout_spec.md)<br>[synthetic_exemplar_bank.md](./references/synthetic_exemplar_bank.md) |

### Bundled Zero-Dependency Scripts (Pure Python 3.10+ Standard Library)

- **Word Continuous Line Exporter (Windows COM)**: [export_word_lines.ps1](./scripts/export_word_lines.ps1) opens a temporary copy of the final clean manuscript `.docx` invisibly in Microsoft Word, enables continuous line numbering (`RestartMode = 0`, `CountBy = 1`), optionally exports the matching numbered PDF, and writes a UTF-8 TSV map (`line_no`, `page_no`, `para_id`, `kind`, `text`) without touching the source file.
- **Line-Number Mapper & JSON Backfiller**: [map_manuscript_lines.py](./scripts/map_manuscript_lines.py) verifies every verbatim manuscript quotation in a `response_to_reviewers` JSON payload against either `--manuscript-docx` (Windows COM) or cross-platform `--line-map <tsv|txt>`, backfills verified `Line N` / `Lines X–Y` (en dash) anchors into a new JSON file (`--out-json`), syncs unambiguous inline prose/table line references, and enforces a strict `--check-only` delivery gate.
- **OOXML Word Generator**: [build_correspondence_docx.py](./scripts/build_correspondence_docx.py) builds Microsoft-Word-clean `.docx` packages for all 3 modes from validated JSON, including native `1.0 pt / 0.75 pt` pure-white three-line tables and aspect-locked inline PNG/JPG drawings (`w:drawing`).
- **Dual OOXML + Stance Auditor**: [audit_correspondence.py](./scripts/audit_correspondence.py) audits `.docx`, `.md`, and `.txt` deliverables across typography, color coding, three-line tables, inline images, word budgets, mandatory structure, bidirectional stance, mutual reviewer blindness, and hygiene gates.
- **Self-Test Verification Suite**: [test_correspondence_skill.py](./tests/test_correspondence_skill.py) validates schemas, end-to-end generation, synthetic exemplars, line mapping/backfill, and defect detection across all 3 modes.

---

## 2. Typography & Package Authority Pointer

All exact twips, paper profiles, per-role spacing/indentation tables, three-line table borders, DrawingML image rules, and deterministic audit codes live in one single source of truth: **[typography_and_layout_spec.md](./references/typography_and_layout_spec.md)**.

Quick orientation:
- **Paper & Font Lock**: A4 Portrait (`72/90 pt` margins; `--paper letter` / `letter_compact` optional), `100%` `Times New Roman` locked across all four OOXML font slots (`ascii`, `hAnsi`, `cs`, `eastAsia`).
- **Size & Ink Ladder**:
  - `initial_cover_letter`: uniform `11.0 pt`, `#000000` only, `0` tables/media, `320–430w`, strictly 1 page.
  - `revision_cover_letter`: uniform `12.0 pt`, `#000000` only, `0` tables/media, Tier 1/2/3 budgets.
  - `response_to_reviewers`: `12.0 pt` Bold titles/headings, `10.5 pt` `#000000` Bold verbatim reviewer comments, `10.5 pt` Primary Blue (`#002FFE` modern default OR `#0070C0` classic, never mixed) Bold `Response: ` + Regular prose + Bold location labels, `9.0 pt` Primary Blue Italic verbatim quotes (`18/9 pt` indent), `1.0 pt / 0.75 pt` pure-white three-line tables (`9.0 pt`), aspect-locked PNG/JPG figures (`<= 14.0 cm`).
- **Hard Residue Invariants**: Track changes OFF, `0` `<w:ins>`/`<w:del>`, `0` Word comments, `0` `<w:highlight>`, `0` paragraph/cell shading (`#EFEFEF` banned), and `0` consecutive blank-Enter spacers.

---

## 3. Five-Stage Operational Workflow

Execute all five stages in order. Never skip directly from raw notes to final `.docx` delivery.

### Stage 1: Intake, Authority Lock & Zero-Fabrication Gate

1. **Collect and lock authoritative sources** (read-only during correspondence drafting):
   - *Initial Cover Letter*: manuscript title page, official article category, target journal name, verified Editor name (or `Editorial Office` / `The Editors`), author list, verified quantitative findings, preprint/ethics/data/conflict status, and corresponding-author contact block.
   - *Revision Cover Letter & Response to Reviewers*: verbatim editorial decision email and complete reviewer reports, final **clean** revised manuscript (sole authority for verbatim quotations and continuous line numbers), tracked revised manuscript (change reference only), final Supplementary Information, frozen statistical tables, and approved high-resolution revised figures.
2. **Enforce zero fabrication**: Never invent manuscript IDs, editor names, co-author affiliations, emails, submission dates, language-editing certificates, statistics, or line numbers. Mark missing fields `[VERIFY: ...]` in intermediate drafts only; zero unresolved markers may remain at final delivery.
3. **Lock continuous Word line numbers (Responses)**: Export and verify `Revised manuscript, Lines X–Y:` via `scripts/map_manuscript_lines.py` (using en dash `–`, never ASCII `-`). Use SI-native anchors (`Supplementary Information, Section S2.1:`, `Table S3:`) for SI excerpts, never main-text line numbers.

### Stage 2: 4-Tier Pre-Draft Triage, Audience Isolation & Structure Lock

1. **Classify every reviewer comment before drafting** (details in [response_to_reviewers_guide.md](./references/response_to_reviewers_guide.md) §2):
   - **Tier 1 (Genuine Error or Overclaim)**: Fix directly with exact corrected values or wording and zero apologies.
   - **Tier 2 (Legitimate Boundary or Clarity Gap)**: State affirmatively what the data resolve and where the boundary sits; run a targeted check on existing data when feasible; keep bulky diagnostics in Methods or SI.
   - **Tier 3 (Reviewer Misreading, Out-of-Scope Demand, or Disputed Choice)**: Push back calmly with concrete data, design scope, sensitivity comparisons, or published precedent. Never cite lack of time, funding, or deadlines, and never scold.
   - **Tier 4 (Irreducible Field-Wide Limit)**: Acknowledge cleanly once in Discussion Limitations; never scatter caveats or apologies.
2. **Present a plain-language author decision brief** for all major or disputed points before finalizing rebuttals (zero internal codes or underscore variable names).
3. **Lock audience visibility and delivery mode**:
   - *Revision Cover Letter*: Use **Mode B (Editor-Only, `Dear Editor,` / `Dear Dr. [Surname],`)** by default for Tier 2 letters with pushbacks/conflicts and all Tier 3 letters. Use **Mode A (`Dear Editor and Reviewers,`)** only when shared with reviewers, with zero cross-reviewer mentions.
   - *Response to Reviewers*: Default to **Isolated Per-Reviewer** standalone files (`--isolated-reviewer`, zero mention of any other reviewer's ID, comment, or recommendation). Use **Combined Single Word File** (optional `Summary of Major Changes` three-line table + page breaks before each reviewer) only when the portal requires one combined upload.

### Stage 3: Calibrated Evidence-Rich Drafting

1. **Apply mode-specific structural blueprints**:
   - *Initial Cover Letter*: Strict 6-part architecture within `320–430` words and 1 page ([initial_cover_letter_guide.md](./references/initial_cover_letter_guide.md)).
   - *Revision Cover Letter*: Tier 1 (`150–220w`), Tier 2 (`260–380w`), or Tier 3 (`280–450w`, `1–1.5` p) ([revision_cover_letter_guide.md](./references/revision_cover_letter_guide.md)).
   - *Response to Reviewers*: Preserve 100% of reviewer comments verbatim in original order and assign adaptive evidence depth ([response_to_reviewers_guide.md](./references/response_to_reviewers_guide.md) §3):
     - **Level A (Major / Disputed)**: 6–12 substantive sentences + 1–5+ complete quote blocks (6-move sequence + local revised figure or compact three-line table when helpful).
     - **Level B (Moderate / Clarification)**: 4–8 focused sentences + 1–2 complete quote blocks (3-move sequence).
     - **Level C (Minor / Editorial)**: 2–4 crisp direct sentences + exact line trace + 1 short complete-sentence quote when prose changed.
     - *Optional Exhaustive Strict-Archive Override* (when the author requests the strict verbatim-archive floor from `bopeng-manuscript-formatting-and-rules`): **Level A** `8–15` sentences + `>= 5` quote blocks; **Level B** `6–10` sentences + `>= 3` quote blocks; **Level C** `3–6` sentences + `1` quote block.
2. **Enforce bidirectional tone and prose hygiene**:
   - Ban apologies, submissive self-deprecation, journal flattery, hype adjectives, stacked hedges, negative defensive openers, non-scientific pushback excuses, hostile rebukes, empty one-line replies, contractions, em dashes inserting clauses, CJK punctuation leaks, reviewer-patch wording inside manuscript quotations, and internal code/underscore strings.
   - Match claim strength strictly to the manuscript's evidence tier and follow `Replace > Compress > Relocate to Methods/SI > Surgical Patch`.

### Stage 4: Line Verification & One-Command OOXML Word Production

```bash
# 1. Inspect exact JSON schema for any mode
python scripts/build_correspondence_docx.py --print-schema initial_cover_letter
python scripts/build_correspondence_docx.py --print-schema revision_cover_letter
python scripts/build_correspondence_docx.py --print-schema response_to_reviewers

# 2. (Responses) Verify verbatim quotes against Word continuous lines & backfill JSON
# Windows (invokes scripts/export_word_lines.ps1 read-only via Word COM):
python scripts/map_manuscript_lines.py \
  --response-json response_r1_draft.json \
  --manuscript-docx Revised_Manuscript_Clean.docx \
  --export-tsv manuscript_lines.tsv \
  --export-pdf Revised_Manuscript_LineNumbered.pdf \
  --out-json response_r1_verified.json

# Cross-platform (Linux / macOS / pre-exported TSV or numbered text):
python scripts/map_manuscript_lines.py \
  --response-json response_r1_draft.json \
  --line-map manuscript_lines.tsv \
  --out-json response_r1_verified.json

# 3. Build Word .docx deliverables (zero third-party dependencies)
python scripts/build_correspondence_docx.py --input initial_cl.json --output Cover_Letter_Initial.docx --mode initial_cover_letter --paper a4
python scripts/build_correspondence_docx.py --input revision_cl.json --output Cover_Letter_Revision.docx --mode revision_cover_letter
python scripts/build_correspondence_docx.py --input response_r1_verified.json --output Response_to_Reviewer_1.docx --mode response_to_reviewers --blue-theme modern
```

### Stage 5: Mandatory Multi-Gate Audit & Visual Proofing

Run deterministic audits on **every** generated deliverable. Do not deliver while any `FAIL` item remains:

```bash
# 1. (Responses) Strict check-only line-number & verbatim quote parity gate
python scripts/map_manuscript_lines.py \
  --response-json response_r1_verified.json \
  --line-map manuscript_lines.tsv \
  --check-only

# 2. OOXML + Stance + Blindness + Hygiene audit
python scripts/audit_correspondence.py --mode initial_cover_letter Cover_Letter_Initial.docx
python scripts/audit_correspondence.py --mode revision_cover_letter Cover_Letter_Revision.docx
python scripts/audit_correspondence.py --mode response_to_reviewers Response_to_Reviewer_1.docx --blue-theme modern --isolated-reviewer --reviewer-num 1 --json-out audit_r1.json
python scripts/audit_correspondence.py --mode response_to_reviewers Response_to_Reviewers.docx --blue-theme modern --json-out audit_combined.json
```

**Delivery Gate Checklist**:
1. `map_manuscript_lines.py --check-only` (Responses) reports `STATUS: READY` (`failed=0, stale=0`) and `audit_correspondence.py` reports `STATUS: READY` (`FAIL=0, WARN=0`). Optionally cross-check stance with sibling `calibrated-scientific-defense/scripts/defense_stance_audit.py --mode response`.
2. **1-page render check (Cover Letters)**: Render `.docx` to PDF/PNG and confirm `page_count == 1` for Initial Cover Letters and Tier 1/2 Revision Cover Letters with balanced whitespace and zero orphaned signature blocks.
3. **Visual & evidence parity (Responses)**: Confirm zero numeric contradictions, unchanged frozen-source SHA-256 hashes, and crisp rendering of every three-line table and inline figure.
4. **File hygiene**: Never overwrite a user's original manuscript or prior correspondence file in place; emit clean versioned `.docx` deliverables.

---

## 4. Division of Labor With Sibling Skills

| Skill | Primary Responsibility | Clean Handoff Boundary |
|---|---|---|
| **`bopeng-coverletter-and-response`** *(THIS SKILL)* | Primary standalone skill for **editorial correspondence**: Initial Cover Letters, Revision Cover Letters (Tiers 1–3), and submission-ready black/blue Word Responses to Reviewers (line mapper + OOXML builder + dual auditor). | Reads frozen clean manuscript, SI, figures, and review reports as read-only inputs; does **not** edit the manuscript `.docx`. Builds fresh `.docx` files from JSON (existing Word letterhead/template injection planned for V1.2). Journal names are *italicized* in Cover Letters here, whereas journal names stay non-italic inside manuscript body prose under `bopeng-manuscript-formatting-and-rules`. |
| **`calibrated-scientific-defense`** | Pre-draft **claim-boundary stress testing**, 4-tier major-revision strategy, **manuscript-side** anti-accretion surgical tracked edits (`track_changes_writer.py`), and companion stance auditing (`defense_stance_audit.py`). | Run first on major revisions to triage comments, calibrate claims, and edit the manuscript `.docx` with tracked changes; once the clean revised manuscript is frozen, hand off to `bopeng-coverletter-and-response` to build and audit the Cover Letter and Response `.docx`. |
| **`bopeng-manuscript-formatting-and-rules`** | Full **manuscript** hard Word layout, 6,500–7,500-word IMRaD architecture, OMML equations, APA 7 references, and verbatim packaging of the author's full manuscript rulebook. | Owns manuscript body formatting and manuscript three-line tables; delegates standalone Cover Letters and Word Responses to `bopeng-coverletter-and-response` (authorizing adaptive Level A/B/C depth by default, with the strict verbatim-archive floor `A: 8–15 / >= 5`, `B: 6–10 / >= 3`, `C: 3–6 / 1` available whenever requested; inherits its `1.0 pt / 0.75 pt` three-line table standard). |
| **`human-plain-scientific-writing`** | Plain-language **manuscript prose** smoothing with strict per-section word-count parity and citation-field protection, or drafting manuscript sections from Chinese notes. | Use for manuscript prose; do not use for correspondence Word layouts or response tables. |
| **`scientific-editage-style`** (`scientific-writing-v3-2`) | Mechanical Editage-style word-boundary **manuscript proofing** (`COARSE`/`FINE`) with strict zero-format-change protection on existing manuscript `.docx` files. | Dedicated strictly to protected manuscript copyediting; never invoke for cover letters or reviewer responses. |
| **`nature-response` / `nature-writing`** *(third-party)* | Nature Portfolio LaTeX cover/response templates and Nature-specific checklists. | Use `bopeng-coverletter-and-response` by default for BoPeng Times New Roman `.docx` correspondence; invoke `nature-response` only when LaTeX `.tex` templates are explicitly requested. |
