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
  4-tier pre-draft triage, calm evidence-backed pushback, Word-verified
  continuous line mapping, and zero-dependency Python OOXML builder and auditor
  scripts. Use whenever drafting, revising, formatting, or auditing a journal
  Cover Letter, Initial Submission Cover Letter, Revision Cover Letter,
  Point-by-Point Response to Reviewers, or Rebuttal (初投信、投稿信、返修信、
  返修Cover Letter、审稿意见回复信、逐点回复、大修回复、小修回复、
  蓝黑Word返修信、重投信、转投信、申诉信).
---

# BoPeng Cover Letter & Point-by-Point Response to Reviewers (V1.0)

This skill produces submission-ready journal correspondence across the full editorial lifecycle: **Initial Submission Cover Letters**, **Revision Cover Letters** (minor, major, resubmission, transfer, and appeal), and **Point-by-Point Responses to Reviewers**. It unites authentic academic Word typography, calibrated non-groveling scientific stance, strict verbatim evidence discipline, and zero-dependency Python OOXML generation and auditing.

Core rule: **Every claim traces to frozen manuscript evidence, every reviewer comment stays 100% verbatim, every Word file builds cleanly from structured JSON with zero formatting residue, and every deliverable passes automated OOXML plus stance auditing before release.**

---

## 1. Mode Router & Reference Map

Identify the exact correspondence mode first, then load the required reference manuals before drafting or generating `.docx` files.

| Workflow Mode | CLI `--mode` Value | Sub-Modes & Use Cases | Required Reference Manuals |
|---|---|---|---|
| **Initial Cover Letter** (`initial-cover-letter`) | `initial_cover_letter` | New journal submission (Elsevier, Wiley, Springer, AGU, Nature Portfolio); strict 1-page, 6-part structure (`320–430` words). | [initial_cover_letter_guide.md](./references/initial_cover_letter_guide.md)<br>[typography_and_layout_spec.md](./references/typography_and_layout_spec.md)<br>[synthetic_exemplar_bank.md](./references/synthetic_exemplar_bank.md) |
| **Revision Cover Letter** (`revision-cover-letter`) | `revision_cover_letter` | **Tier 1** concise minor revision (`150–220` w, clean pass `120–250` w); **Tier 2** substantive major revision summary (`260–380` w, clean pass `220–450` w); **Tier 3** resubmission after rejection (`3A`), journal transfer/cascade (`3B`), or formal appeal (`3C`) (`280–450` w, `1–1.5` pages). | [revision_cover_letter_guide.md](./references/revision_cover_letter_guide.md)<br>[typography_and_layout_spec.md](./references/typography_and_layout_spec.md)<br>[synthetic_exemplar_bank.md](./references/synthetic_exemplar_bank.md) |
| **Response to Reviewers** (`response-to-reviewers`) | `response_to_reviewers` | **Isolated Per-Reviewer** standalone files (verified with `audit_correspondence.py --isolated-reviewer`, default for mutually blind portals) or **Combined Single Word File** (optional cover note + `Summary of Major Changes` three-line table + page-broken reviewer sections). | [response_to_reviewers_guide.md](./references/response_to_reviewers_guide.md)<br>[typography_and_layout_spec.md](./references/typography_and_layout_spec.md)<br>[synthetic_exemplar_bank.md](./references/synthetic_exemplar_bank.md) |

### Bundled Zero-Dependency Scripts (Pure Python 3.10+ Standard Library)

- **OOXML Word Generator**: [build_correspondence_docx.py](./scripts/build_correspondence_docx.py) builds Microsoft-Word-clean `.docx` packages for all 3 modes from validated JSON, including native `1.0 pt / 0.75 pt` three-line tables and aspect-locked inline PNG/JPG drawings (`w:drawing`).
- **Dual OOXML + Stance Auditor**: [audit_correspondence.py](./scripts/audit_correspondence.py) audits `.docx`, `.md`, and `.txt` deliverables across typography, color coding, three-line tables, inline images, word budgets, mandatory structure, bidirectional stance, mutual reviewer blindness, and hygiene gates.
- **Self-Test Verification Suite**: [test_correspondence_skill.py](./tests/test_correspondence_skill.py) validates end-to-end generation and defect detection across all 3 modes.

---

## 2. Quick-Reference Typography & Color Coding Contract

All constants below match the authoritative unified OOXML specification verbatim. Consult [typography_and_layout_spec.md](./references/typography_and_layout_spec.md) for full twip tables, JSON schemas, and per-role spacing.

### 2.1 Mode-Level Master Contract

| Mode (`--mode`) | Default Paper & Margins | Font | Size Ladder (`w:sz`) | Ink Palette | Three-Line Tables & Media | Target Word Budget |
|---|---|---|---|---|---|---|
| `initial_cover_letter` | A4 (`11906×16838 dxa`; `--paper letter` opt., `letter_compact` T/B `1304 dxa`) · T/B `72 pt` (`1440`), L/R `90 pt` (`1800`) | `Times New Roman` (all 4 slots) | `11.0 pt` (`22`) uniform | `#000000` only (`Bold` on signature name / optional title or referee heading; *Italic* on journal names & binomials) | `0` tables, `0` media | `320–430w` (pass `250–460w`, 1 page) |
| `revision_cover_letter` | A4 (`11906×16838 dxa`; `--paper letter` opt.) · T/B `72 pt` (`1440`), L/R `90 pt` (`1800`) | `Times New Roman` (all 4 slots) | `12.0 pt` (`24`) uniform | `#000000` only (`Bold` on Manuscript ID/Title banner, item labels, & signature name; *Italic* on journal names) | `0` tables, `0` media | Tier 1: `120–250w` (`150–220w` target, 1 p); Tier 2: `220–450w` (`260–380w` target, 1 p); Tier 3: `280–450w` (`1–1.5` p) |
| `response_to_reviewers` | A4 (`11906×16838 dxa`; `--paper letter` opt.) · T/B `72 pt` (`1440`), L/R `90 pt` (`1800`) | `Times New Roman` (all 4 slots) | `12.0 pt` (`24`) title/section headings · `10.5 pt` (`21`) metadata/comments/responses/captions · `9.0 pt` (`18`) quotes/tables/notes | `#000000` Bold comments/headings · **`#002FFE`** (`modern`) or **`#0070C0`** (`classic`) Bold `Response:` / Regular prose / Italic quotes | Three-line: `1.0 pt` (`sz="8"`) top/bottom, `0.75 pt` (`sz="6"`) header divider, `none` vertical/body, white fill · Inline PNG/JPG `w:drawing` aspect-locked `<= 14.0 cm` | No upper cap (adaptive Level A/B/C depth; `>= 80w`) |

### 2.2 Response-to-Reviewers Semantic Role & Spacing Reference

| Semantic Role | Size (`w:sz`) | Color & Style | Alignment | Indents (`L / R / First / Hang`) | Spacing (`Before / After` pt) | Line Spacing (`w:line`) |
|---|---|---|---|---|---|---|
| **Document Title** | `12.0 pt` (`24`) | `#000000` Bold | `left` | `0 / 0 / 0 / 0 pt` | `0 / 3 pt` (`keepNext`) | `1.15x` (`276`) |
| **Metadata Lines** (`Manuscript ID`, `Title`, `Journal`, `Revision Stage`) | `10.5 pt` (`21`) | `#000000` Bold label + Regular value (*Journal* Italic) | `left` | `0 / 0 / 0 / 0 pt` | `0 / 2 pt` (`0 / 8 pt` on final line, `keepNext`) | `1.15x` (`276`) |
| **Major Section Heading** (`Response to Reviewer #1`) | `12.0 pt` (`24`) | `#000000` Bold | `left` | `0 / 0 / 0 / 0 pt` | `12 / 6 pt` (`keepNext`, optional `pageBreakBefore`) | `1.15x` (`276`) |
| **Subgroup Heading** (`Major Comments`) | `10.5 pt` (`21`) | `#000000` Bold | `left` | `0 / 0 / 0 / 0 pt` | `8 / 4 pt` (`keepNext`) | `1.15x` (`276`) |
| **Verbatim Reviewer Comment** | `10.5 pt` (`21`) | `#000000` Bold | `both` | `0 / 0 / 0 / 0 pt` | `9 / 4 pt` (`keepNext` on final comment para) | `1.15x` (`276`) |
| **`Response: ` Lead & Reply Prose** | `10.5 pt` (`21`) | Primary Blue (`#002FFE` or `#0070C0`): Bold `Response: ` + Regular prose | `both` | `0 / 0 / 0 / 0 pt` (bullets: `18 / 0 / 0 / 12 pt`) | `0 / 5 pt` (bullets: `0 / 4 pt`) | `1.15x` (`276`) |
| **Quotation Location Label** (`Revised manuscript, Lines X–Y:`) | `10.5 pt` (`21`) | Primary Blue Bold | `left` | `0 / 0 / 0 / 0 pt` | `3 / 2 pt` (`keepNext`) | `1.15x` (`276`) |
| **Verbatim Manuscript / SI Quote** | `9.0 pt` (`18`) | Primary Blue Italic | `both` | `18 / 9 / 0 / 0 pt` (`360 / 180 dxa`) | `0 / 5 pt` | `1.10x` (`264`) |
| **Table Caption / Table Cells / Table Note** | `10.5 pt` (`21`) caption · `9.0 pt` (`18`) cells & note | `#000000` (Bold label & header row; Regular body & note) | `left` (numeric cols optional `center`/`right`) | `0 / 0 / 0 / 0 pt` (cell pad `3/3/5/5 pt`) | Caption `6 / 3 pt` (`keepNext`); cells `1 / 1 pt`; note `2 / 6 pt` | `1.10x` (`264`) caption · `1.05x` (`252`) cells/note |
| **Inline Figure & Caption** | Native PNG/JPG · `10.5 pt` (`21`) caption | Aspect-locked `w:drawing` (`<= 14.0 cm` W, `<= 18.5 cm` H) · `#000000` caption | `center` figure · `both` caption | `0 / 0 / 0 / 0 pt` | Figure `6 / 3 pt` (`keepNext`); caption `0 / 7 pt` | `1.0x` (`240`) figure · `1.10x` (`264`) caption |

### 2.3 Hard Package Invariants (All 3 Modes)

- **Zero formatting residue**: `<w:trackRevisions>` absent, `0` `<w:ins>`/`<w:del>`, `0` Word comments (`word/comments.xml` absent), `0` `<w:highlight>` elements (including yellow template placeholders), `0` paragraph or table-cell shading fills (`#EFEFEF` banned), and `0` consecutive blank-paragraph Enter spacers.
- **Font and color lock**: `Times New Roman` explicitly written to all four font slots (`ascii`, `hAnsi`, `cs`, `eastAsia`) in `word/styles.xml` and every run. Cover letters use `#000000` only; Responses lock strictly one blue hue (`#002FFE` or `#0070C0`, never `#0000FF` or mixed hues).
- **Header/Footer geometry**: `36.0 pt` (`1.27 cm`, `720 dxa`) top and bottom distances, empty by default on 1-page cover letters. Printable A4 width is exactly `8306 dxa` (`415.3 pt`, `14.65 cm`, `5,274,310 EMU`); printable Letter width is `8640 dxa` (`5,486,400 EMU`).

---

## 3. Five-Stage Operational Workflow

Execute all five stages in order. Never skip directly from raw notes to final `.docx` delivery.

### Stage 1: Intake, Authority Lock & Zero-Fabrication Gate

1. **Collect and lock authoritative sources** (read-only during correspondence drafting):
   - *Initial Cover Letter*: manuscript title page, official article category, target journal name, verified Editor name (or generic `Editorial Office` / `The Editors`), author list, verified quantitative findings from the manuscript, preprint/ethics/data/conflict status, and corresponding-author contact block.
   - *Revision Cover Letter & Response to Reviewers*: verbatim editorial decision email and complete reviewer reports, final **clean** revised manuscript (sole authority for verbatim quotations and continuous line numbers), tracked revised manuscript (change reference only), final Supplementary Information, frozen statistical tables, and approved high-resolution revised figures.
2. **Enforce zero fabrication**: Never invent manuscript IDs, editor names, co-author affiliations, emails, submission dates, language-editing certificates, statistics, or line numbers. If any required field is missing, stop and ask the user (or mark `[VERIFY: ...]` in an intermediate draft only; zero unresolved markers may remain at final delivery).
3. **Lock continuous Word line numbers (Responses)**: Derive `Revised manuscript, Lines X–Y:` strictly from a real Microsoft Word render of the final clean manuscript with continuous line numbering enabled (using an en dash `–`, never an ASCII hyphen `-`). For SI material, use SI-native anchors (`Supplementary Information, Section S2.1:`, `Table S3:`), never main-text line numbers.

### Stage 2: 4-Tier Pre-Draft Triage, Audience Isolation & Structure Lock

1. **Classify every reviewer comment before drafting** (Responses and Tier 2/3 Revision Cover Letters):
   - **Tier 1 (Genuine Error or Overclaim)**: Fix directly with exact corrected values or wording and zero apologies.
   - **Tier 2 (Legitimate Boundary or Clarity Gap)**: State affirmatively what the data resolve and where the empirical boundary sits; run a targeted check on existing data when feasible; keep bulky diagnostics in Methods or SI.
   - **Tier 3 (Reviewer Misreading, Out-of-Scope Demand, or Disputed Choice)**: Push back calmly with concrete data, design scope, sensitivity comparisons, or published precedent. Never cite lack of time, funding, or deadlines, and never scold the reviewer.
   - **Tier 4 (Irreducible Field-Wide Limit)**: Acknowledge cleanly once in Discussion Limitations; never scatter caveats or apologies across the manuscript or response.
2. **Present a plain-language author decision brief** for all major or disputed points before finalizing rebuttals (zero internal workflow codes or underscore variable names).
3. **Lock audience visibility and delivery mode**:
   - *Revision Cover Letter*: Use **Mode B (Editor-Only, `Dear Editor,` / `Dear Dr. [Surname],`)** by default for Tier 2 letters with pushbacks or conflicting reviewer comments and for all Tier 3 letters. Use **Mode A (`Dear Editor and Reviewers,`)** only when the journal shares cover letters with reviewers, with zero cross-reviewer mentions.
   - *Response to Reviewers*: Default to **Isolated Per-Reviewer standalone files** (verified via `audit_correspondence.py --isolated-reviewer`, zero mention of any other reviewer's ID, comment, or recommendation) whenever the portal supports separate uploads or follows mutually blind peer review. Use **Combined Single Word File** (with optional `Summary of Major Changes` three-line table at the top and page breaks before each reviewer) only when the journal requests one combined upload.

### Stage 3: Calibrated Evidence-Rich Drafting

1. **Apply mode-specific structural blueprints**:
   - *Initial Cover Letter*: Strict 6-part architecture (Date & Header, Salutation with comma, Opening Submission Statement, 2–3 tight Scientific Value & Specific Journal Fit paragraphs containing verified unit-bearing numbers, Mandatory Declarations with truth-preserving preprint clause and co-author approval, Closing & Signature) within `320–430` words and 1 page.
   - *Revision Cover Letter*: Match Tier 1 (`150–220` w, verified file manifest synced to actual uploaded files), Tier 2 (`260–380` w, bold 2-line `Re:` banner + 3–5 bold-anchored numbered substantive upgrades + verified file confirmation), or Tier 3 (`280–450` w, `1–1.5` pages, transparent prior-ID/decision anchor + numbered decisive upgrades or forensic appeal grounds).
   - *Response to Reviewers*: Preserve 100% of reviewer comments verbatim in original order. Assign adaptive evidence depth to each comment (and honor the stricter exhaustive floor of `8–15` sentences + `>= 5` quote blocks / existing Word template preservation whenever the author requests strict verbatim-archive depth):
     - **Level A (Major / Disputed)**: 6–12 substantive author sentences (or 8–15 sentences + `>= 5` quote blocks in exhaustive mode; 6-move sequence: direct verdict, scientific rationale/data, exact locations, 1–5+ complete verbatim quote blocks, local revised figure or compact three-line table when helpful, bounded close).
     - **Level B (Moderate / Clarification)**: 4–8 focused sentences + 1–2 complete verbatim quote blocks (3-move sequence).
     - **Level C (Minor / Editorial)**: 2–4 crisp direct sentences + exact line trace + 1 short complete-sentence quote when prose changed.
2. **Enforce bidirectional tone and prose hygiene**:
   - Ban apologies, submissive self-deprecation, journal flattery, hype adjectives, stacked hedges, negative defensive openers, non-scientific pushback excuses, hostile rebukes, empty one-line replies, English contractions, em dashes inserting clauses, CJK punctuation leaks, reviewer-patch wording inside manuscript quotations, and internal code/underscore strings.
   - Match claim strength strictly to the manuscript's evidence tier (never upgrade observational correlation to causation in a Response). Follow the anti-accretion hierarchy (`Replace > Compress > Relocate to Methods/SI > Surgical Patch`).

### Stage 4: One-Command OOXML Word Production

Inspect the exact input JSON schema for the target mode, assemble the validated payload (using inline markup `**bold**`, `*italic*`, `***bold italic***`, `^{sup}`, `_{sub}` where needed), and build the `.docx` directly with zero third-party dependencies:

```bash
# Inspect exact JSON schema for any mode
python scripts/build_correspondence_docx.py --print-schema initial_cover_letter
python scripts/build_correspondence_docx.py --print-schema revision_cover_letter
python scripts/build_correspondence_docx.py --print-schema response_to_reviewers

# Build Initial Cover Letter (A4 default, or --paper letter / letter_compact)
python scripts/build_correspondence_docx.py \
  --input initial_cl.json \
  --output Cover_Letter_Initial.docx \
  --mode initial_cover_letter \
  --paper a4

# Build Revision Cover Letter (A4 default)
python scripts/build_correspondence_docx.py \
  --input revision_cl.json \
  --output Cover_Letter_Revision.docx \
  --mode revision_cover_letter

# Build Response to Reviewers (modern #002FFE default, or --blue-theme classic for #0070C0)
python scripts/build_correspondence_docx.py \
  --input response_r1.json \
  --output Response_to_Reviewer_1.docx \
  --mode response_to_reviewers \
  --blue-theme modern
```

### Stage 5: Mandatory Dual Audit & Visual Proofing

Run the deterministic auditor on **every** generated `.docx` (and optionally on intermediate `.md` drafts). Do not deliver while any `FAIL` item remains.

```bash
# Audit Initial Cover Letter
python scripts/audit_correspondence.py --mode initial_cover_letter Cover_Letter_Initial.docx

# Audit Revision Cover Letter
python scripts/audit_correspondence.py --mode revision_cover_letter Cover_Letter_Revision.docx

# Audit Isolated Single-Reviewer Response (mutual blindness check active)
python scripts/audit_correspondence.py \
  --mode response_to_reviewers Response_to_Reviewer_1.docx \
  --blue-theme modern \
  --isolated-reviewer \
  --reviewer-num 1 \
  --json-out audit_r1.json

# Audit Combined Multi-Reviewer Response
python scripts/audit_correspondence.py \
  --mode response_to_reviewers Response_to_Reviewers.docx \
  --blue-theme modern \
  --json-out audit_combined.json
```

**Delivery Gate Checklist**:
1. `audit_correspondence.py` reports `STATUS: READY` (`FAIL = 0, WARN = 0`; or `PASS_WITH_WARNINGS` only with explicit justified notes). When running a major-revision workflow alongside sibling `calibrated-scientific-defense`, optionally run `calibrated-scientific-defense/scripts/defense_stance_audit.py --mode response` as a companion stance cross-check.
2. **1-page render check (Cover Letters)**: Render `.docx` to PDF/PNG (via Word or LibreOffice + Poppler) and visually verify `page_count == 1` for Initial Cover Letters and Tier 1/2 Revision Cover Letters, with balanced bottom whitespace and zero orphaned signature blocks.
3. **Evidence parity (Major Responses)**: Verify 100% character-for-character match between every verbatim quote block and the final clean manuscript, 100% continuous line-number parity across prose, quote labels, and summary tables, zero numeric contradictions, and crisp visual rendering of all embedded three-line tables and figures.
4. **File hygiene**: Never overwrite a user's original manuscript or prior correspondence file in place when no version control is active; emit clean versioned `.docx` deliverables.

---

## 4. Division of Labor With Sibling Skills

Use the right skill for each stage of manuscript preparation so responsibilities never overlap or conflict:

| Skill | Primary Responsibility | Clean Handoff Boundary |
|---|---|---|
| **`bopeng-coverletter-and-response`** *(THIS SKILL)* | Primary standalone skill for **editorial correspondence**: Initial Cover Letters, Revision Cover Letters (Tiers 1–3), and submission-ready black/blue Word Responses to Reviewers (OOXML generator + dual auditor). | Supersedes embedded response workflows for standalone Word correspondence. Reads frozen clean manuscript, SI, figures, and review reports as read-only inputs; does **not** edit the manuscript `.docx`. Note typography scoping: journal names are *italicized* in Cover Letters here, whereas journal names stay non-italic inside manuscript body prose under `bopeng-manuscript-formatting-and-rules`. |
| **`calibrated-scientific-defense`** | Pre-draft **claim-boundary stress testing**, 4-tier major-revision strategy, **manuscript-side** anti-accretion surgical tracked edits (`track_changes_writer.py`), and companion stance auditing (`defense_stance_audit.py`). | Run first on major revisions to calibrate claims and edit the manuscript `.docx` with tracked changes; once the clean revised manuscript is frozen, switch to `bopeng-coverletter-and-response` to draft, build, and audit the Cover Letter and Response `.docx` (optionally cross-checking stance with `defense_stance_audit.py --mode response`). |
| **`bopeng-manuscript-formatting-and-rules`** | Full **manuscript** hard Word layout, 6,500–7,500-word IMRaD architecture, OMML equations, APA 7 references, and verbatim packaging of the author's full manuscript rulebook. | Owns manuscript body formatting and manuscript three-line tables; `bopeng-coverletter-and-response` inherits its `1.0 pt / 0.75 pt` three-line table standard and handles correspondence deliverables (supporting exhaustive `8–15` sentence / `>= 5` quote blocks and existing template preservation when requested). |
| **`human-plain-scientific-writing`** | Plain-language **manuscript prose** smoothing with strict per-section word-count parity and Zotero/EndNote/NoteExpress citation-field protection, or drafting manuscript sections from Chinese notes. | Use when polishing or drafting manuscript sections; do not use it to build correspondence Word layouts or three-line response tables. |
| **`scientific-editage-style`** (`scientific-writing-v3-2`) | Mechanical Editage-style word-boundary **manuscript proofing** (`COARSE`/`FINE`) with strict zero-format-change and citation-field protection on existing manuscript `.docx` files. | Dedicated strictly to protected manuscript copyediting; never invoke it to compose or reformat cover letters or reviewer responses. |
| **`nature-response` / `nature-writing`** *(third-party)* | Nature Portfolio LaTeX cover/response templates and Nature-specific correspondence routines. | Use `bopeng-coverletter-and-response` by default for BoPeng Times New Roman `.docx` correspondence; invoke `nature-response` only when LaTeX `.tex` templates or Nature-specific correspondence checklists are explicitly requested. |
