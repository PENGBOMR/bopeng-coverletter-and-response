# Operational Handbook: Point-by-Point Response to Reviewers

This reference manual defines the complete operational standard for planning, triaging, drafting, formatting, and auditing Point-by-Point Responses to Reviewers in `bopeng-coverletter-and-response` (V1.0). Every typography, layout, color, table, image, and audit parameter in this handbook is locked to `./typography_and_layout_spec.md`, `scripts/build_correspondence_docx.py`, and `scripts/audit_correspondence.py`.

Core objective: produce a clean, reviewer-centered Word document that lets every referee verify each revision immediately without hunting across files, while maintaining steady scientific posture (neither apologetic concession nor unsupported pushback) and preventing manuscript bloat.

---

## 1. Authority Lock and Verbatim Reviewer-Record Preservation

### 1.1 Two-Phase Operational Separation

Separate major-revision execution into two distinct phases so quotations, numbers, and line references never drift out of sync with the submitted files:

1. **Phase A (Authorized Revision Strategy and Manuscript Surgery, only when manuscript editing is in scope)**:
   - Extract verbatim reviewer comments and run the 4-Tier Pre-Draft Triage (Section 2).
   - Present a plain-language triage brief for author approval before altering scientific framing or declining requests.
   - Apply manuscript edits following the 4-Step Anti-Accretion Hierarchy (Section 6.2), preserving word-scale tracked changes and citation fields in the revised manuscript.
   - Freeze the final clean manuscript, tracked manuscript, Supplementary Information (SI), statistical tables, and approved figures before moving to Phase B.

2. **Phase B (Read-Only Response Production and Verification)**:
   - Inventory and record SHA-256 hashes of every authoritative source before drafting:
     1. Editorial decision letter and verbatim reviewer comments;
     2. Final **clean** revised manuscript and its Word-rendered continuous line numbering (the sole quotation and line-reference authority; consult the tracked manuscript only to verify what changed unless explicitly directed otherwise);
     3. Final Supplementary Information (SI);
     4. Frozen statistical tables and analysis outputs;
     5. Approved revised figures and tables;
     6. Optional existing Response Word template (when updating an established draft).
   - Treat all frozen authorities as strictly read-only. If a planned Response claim lacks support in the final clean manuscript, or if a quotation diverges by even one word or digit, stop that claim and report the evidence gap. Never bridge an evidence gap by writing stronger claims in the Response than the manuscript supports, and never edit a frozen source silently just to support Response wording.

### 1.2 100% Verbatim Reviewer-Record Preservation

- Reproduce every editor instruction and reviewer comment **100% verbatim, complete, separate, and in its original order**.
- Never shorten, paraphrase, merge two separate comments, insert ellipses into reviewer wording, or silently fix reviewer typos, punctuation, or contractions.
- Keep the original numbering labels (such as `Comment 1`, `1.`, `Major Comment 1`, or `L. 143–145`) verbatim as received. When an unnumbered paragraph raises multiple distinct issues, either keep the full verbatim paragraph intact and address each sub-issue in clearly labeled order, or split into `Comment 1.1` and `Comment 1.2` only when every single character of the original text is preserved without omission.
- Compare all final reviewer comment blocks character-for-character against the authoritative decision email before delivery.

### 1.3 Dual-Scope Lexical Auditing

Always partition automated checks by text ownership:

- **Reviewer Comment Blocks** (Black Bold `#000000` in `.docx`, or text between comment heading and `Response:` in `.md`/`.txt`): audit strictly for verbatim fidelity against the decision letter. Reviewer wording is quoted evidence, not author prose; reviewer typos, contractions, hyphenated line ranges, or mentions of other reviewers inside verbatim reviewer quotes must never trigger false prose-hygiene failures.
- **Author Response Text** (Primary Blue `#002FFE` / `#0070C0`, plus Black Regular opening cover note): enforce all stance, anti-apology, anti-flattery, evidence-backed pushback, formal register, micro-typography, internal-code, and scientific-boundary rules strictly on author-written text.

---

## 2. Four-Tier Pre-Draft Triage Matrix

Never jump straight into agreeing with every comment, apologizing repeatedly, or appending defensive paragraphs to the manuscript. Classify **every** editor and reviewer comment into one of four tiers before drafting a single reply.

### 2.1 Triage Decision Matrix

| Tier | Diagnosis | Calibrated Posture and Action | Manuscript Footprint |
|---|---|---|---|
| **Tier 1: Genuine Error or Overclaim** | Verified calculation, unit, indexing, or code error; numerical mismatch across Abstract, Results, and Tables; statistical violation; or claim exceeding the evidence tier (for example, correlational results phrased as causation). | **Fix directly without apologizing.** Use zero apology terms (`sorry`, `apologize`, `regrettably`). State clearly what was audited, what changed, the exact updated value or wording, and whether the main conclusion still holds. | Targeted surgical correction at the exact affected sentence, table, or figure. |
| **Tier 2: Legitimate Boundary or Clarity Gap** | Missing methodological detail (averaging windows, harmonization protocol, validation split), unstated applicability domain or extrapolation error, or a plausible alternative explanation testable with existing data. | **Positive scope delimitation plus targeted check.** State affirmatively what the dataset resolves and where the empirical boundary lies (never `Unfortunately we could only...`). Run a targeted diagnostic or sensitivity check on existing data when feasible. | Replace or tighten existing text first; relocate bulky diagnostic tables to Methods or SI. |
| **Tier 3: Reviewer Misreading, Out-of-Scope Demand, or Disputed Choice** | Evidence is already in the paper (presentation was subtle), the reviewer requests a new multi-year field campaign or separate project outside the core question, or the reviewer prefers an alternative method that performs no better empirically. | **Calm, evidence-backed pushback.** Never cite lack of time, funding, compute, or deadlines; never scold (`the reviewer failed to read`). Anchor every pushback in exact manuscript data, sensitivity benchmarks, study-design scope, or published precedent. Add a 1-sentence clarity bridge only if the original wording invited misreading. | `0–1` sentence clarity edit, or no main-text change (optional SI benchmark if evaluated). |
| **Tier 4: Irreducible Universal Data Limit** | Critique targets an inherent discipline-wide constraint (such as sparse multi-decadal records or static baseline soil maps) that no existing dataset can satisfy. | **Single-location honesty.** Acknowledge cleanly once in the dedicated Discussion Limitations paragraph as an explicit boundary and concrete future priority. Never scatter caveats or apologies across the Abstract, Introduction, and Results. | Consolidated `1–2` sentences in Discussion Limitations only (zero duplication elsewhere). |

### 2.2 Plain-Language Author Triage Brief (Mandatory Checkpoint)

Before executing manuscript changes or writing major pushbacks, present the author with a compact triage table written in plain everyday scientific language. **Zero internal codes or underscore identifiers** (such as `OptionB`, `gate_v06`, `Model A`, `R1_M2`, or `site_class`) are allowed in the decision brief:

| Reviewer Question (Plain Summary) | Tier | Evidence We Already Hold | Proposed Stance | Manuscript Cost and Reviewer Risk |
|---|---|---|---|---|
| Flags mismatch between spring flux in Table 2 and Abstract | Tier 1 | Verified discharge conversion scripts across all 42 monitored catchments | Recompute Table 2, verify Abstract alignment, report unchanged land-use ranking without apologizing | Net 0 words; zero risk (direct factual correction) |
| Doubts predictive transferability to unsampled watersheds | Tier 2 | Catchment coordinates enable 50 km spatial block cross-validation on existing records | Run 50 km block CV, place full residual table in SI, add 1 boundary sentence in Methods and Limitations | +2 sentences in main text; low risk, increases transparency |
| Requests a new 3-year dual-isotope field tracer campaign | Tier 3 | Study synthesizes 16-year monitoring records across 42 gauging stations | Decline new fieldwork on observational-synthesis scope grounds; confirm denitrification is framed as literature context | 0–1 clarifying phrase in Discussion; moderate risk, mitigated by scope and precedent |
| Notes that soil drainage class is held static across 16 years | Tier 4 | Standard baseline constraint across national soil survey grids | State fixed-soil baseline once in Methods and consolidate once in Discussion Limitations | +1 sentence in Limitations; low risk |

---

## 3. Adaptive Evidence-Depth Tiers and Internal Reply Structure

Every comment receives both a **Triage Tier (1–4)** and an **Evidence-Depth Level (A, B, or C)**. Sentence and quotation ranges below are calibration targets scaled to substantive complexity, never padding quotas. Count only author-written prose sentences (excluding verbatim reviewer comments and quoted manuscript or SI passages).

### 3.1 Adaptive Depth Tier Matrix

| Depth Level | Comment Scope | Author Prose Target | Verbatim Quotation Blocks | Local Visual Evidence | Internal Architecture |
|---|---|---|---|---|---|
| **Level A (Major)** | Study design, estimand, statistical modeling, title or global reframing, major numerical corrections, uncertainty validation, mechanisms, or major disputed critiques affecting the core argument | **6–12 substantive sentences** (up to 15 only for whole-manuscript reframing) | **1–5+ complete blocks** matched strictly to how many manuscript or SI sections materially changed (1–2 for localized analysis; 3–5+ across Abstract, Methods, Results, Discussion, and SI for global reframing) | Embed approved revised figure and/or compact three-line diagnostic table whenever it reduces reviewer effort | **6-Step Evidence-Rich Sequence** |
| **Level B (Moderate)** | Substantive clarification, localized methods detail, predictor time windows, literature positioning, bounded limitation, or localized text revision | **4–8 focused sentences** | **1–2 complete blocks** (complete sentences or coherent paragraph) | Optional compact excerpt table when reporting a targeted sensitivity check | **3-Step Focused Sequence** |
| **Level C (Minor / Editorial)** | Narrow editorial edit, unit or symbol fix, typography, citation formatting, figure-label tweak, or text relocation | **2–4 crisp direct sentences** | **1 short complete-sentence quote** when prose changed (or exact global scope trace when only mechanical formatting changed) | None (unless the comment specifically asks to inspect a revised visual) | **3-Step Crisp Sequence** |
| **Tier 3 Pushback Overlay** | Misreading, out-of-scope demand, or retained method backed by empirical comparison | **3–7 calm sentences** | **0–1 short quote** (existing anchor or 1-sentence clarity addition) | Optional compact three-line benchmark table comparing the retained and suggested methods | **Calm Verdict -> Evidence / Scope / Precedent -> Anchor / Clarity -> Bounded Close** |

### 3.2 Level A: 6-Step Internal Architecture

Build every Level A reply in this exact logical sequence:

1. **Sincere Uptake and Clear Verdict (1–2 sentences)**: Lead immediately with a clear verdict (`agree`, `agree in part`, or calm `retain/disagree`) and restate the core scientific issue in the authors' own words. Skip theatrical gratitude and never open consecutive comments with identical boilerplate (`We thank the reviewer for this insightful comment`).
2. **Scientific Rationale and Risk (1–2 sentences)**: Explain why the point matters for inference, reproducibility, estimand clarity, or reader interpretation.
3. **Specific Analysis, Changes, and Verified Locations (2–4 sentences)**: Report exact recalculations, sensitivity checks, or structural updates (preserving sample size, units, confidence-interval method, multiplicity adjustment, and numeric precision) and name every affected section, Word-verified line range (`Lines X–Y`), figure, table, or SI item. State explicitly whether text was added, replaced, narrowed, relocated, or deleted.
4. **Complete Verbatim Manuscript and SI Quotations**: Introduce each block with `Revised manuscript, Section X.Y, Lines X–Y:` (or `Supplementary Information, Section/Table SX:`) followed by complete sentences or a coherent paragraph copied verbatim from the final clean source. Never paste truncated sentence fragments; use explicit `[...]` only for verified intentional omissions within a long paragraph.
   - *Title Change Rule*: When a comment prompted a title revision, display explicit `Original title:` and `Revised title:` lines inside the primary relevant reply and explain how the new title aligns estimand, scope, and duration.
   - *Statistical Reconstruction Rule*: Specify the experimental unit, primary estimand, final model structure, multiplicity adjustment, spatial or repeated-measures structure, uncertainty display, sensitivity analysis role, and inference boundary. Summarize in a compact 4-column three-line table (`Analysis | Experimental unit | Final model | Inference`) whenever several comments depend on the same statistical architecture.
5. **Local Embedded Visual Evidence (when materially helpful)**: Reproduce the approved revised figure or compact three-line table directly below the quotation so the reviewer can inspect the update in place.
6. **Bounded Scientific Close (1 sentence)**: State concisely what the revised evidence now supports and where the remaining empirical or design boundary sits.

### 3.3 Level B and Level C: 3-Step Concise Architecture

#### Level B (Moderate Clarification or Localized Revision, 4–8 sentences)
1. **Direct Answer and Scientific Uptake (1–2 sentences)**: Give the factual answer or methodological clarification immediately and identify the ambiguity closed.
2. **Exact Revision and Location (2–4 sentences)**: Summarize what changed (with key verified numbers or rationale) and cite exact sections and Word-verified line ranges (`Lines X–Y`).
3. **Complete Verbatim Quote Block (+ Optional Bounded Close, 1–2 sentences)**: Provide 1–2 complete verbatim passages matching the clean manuscript character-for-character, closing with one bounded sentence when useful.

#### Level C (Minor, Editorial, or Unit Correction, 2–4 sentences)
1. **Direct Action Statement (1 sentence)**: State the exact correction, deletion, or consistency sweep plainly (ban empty replies such as `Done.` or `Revised accordingly.`).
2. **Exact Location Trace (1 sentence)**: Cite the Word-verified line range (`Revised manuscript, Section X.Y, Lines X–Y:`) or exact global sweep scope (for example, all concentration units audited across Results and Figures 2–4).
3. **Short Complete-Sentence Quote (1 block when prose changed)**: Reproduce the complete corrected sentence in Italic Blue so the fix is verifiable on sight.

### 3.4 Visual Evidence Governance and Repetition Control

- Reproduce every materially revised main figure or diagnostic table locally at least once under the comment that relies on it most directly.
- Introduce each embedded figure with a concise lead-in (`Reproduced below for the reviewer's convenience:` or `The revised figure is reproduced below for clarity.`). Use the approved manuscript or SI image file; never describe an approved manuscript figure as newly generated solely for the Response.
- Cap visual repetition to **at most 3 appearances** of the same figure or table across one Response document unless explicitly approved otherwise.
- Never paste wholesale multi-page SI tables into the Response. Present a compact three-line summary or representative excerpt (`<= 12–15` rows) and point to the full SI table.
- When two comments from the **same reviewer** overlap, answer each independently enough to close it, cross-reference briefly (`As detailed under Comment 2 above`), and focus each reply on its distinct angle without pasting identical long paragraphs twice.

---

## 4. Visual, Typography, Color Coding, and OOXML Standard

All visual parameters below match `./typography_and_layout_spec.md` and `scripts/build_correspondence_docx.py --mode response_to_reviewers` verbatim.

### 4.1 Page Geometry, Font Lock, and Ink Palette

| Property | Canonical V1.0 Standard (`response_to_reviewers`) | Audit Enforcement (`audit_correspondence.py`) |
|---|---|---|
| **Paper Size** | **A4 portrait**: `595.3 × 841.9 pt` (`21.0 × 29.7 cm`, `11906 × 16838 dxa`). US Letter (`--paper letter`, `612.0 × 792.0 pt`, `12240 × 15840 dxa`) accepted only when requested. | `PAGE-01`: Non-A4/Letter or landscape = `FAIL`; Letter in response mode = `WARN`. |
| **Page Margins** | Top/Bottom **`72.0 pt`** (`2.54 cm`, `1440 dxa`); Left/Right **`90.0 pt`** (`3.175 cm`, `1800 dxa`); Header/Footer distance **`36.0 pt`** (`1.27 cm`, `720 dxa`). Printable A4 text width = `415.3 pt` (`14.65 cm`, `8306 dxa`, `5,274,310 EMU`). | `PAGE-02`: Clean pass T/B `63–75 pt`, L/R `69–93 pt`; `< 54 pt` or `> 108 pt` = `FAIL`. |
| **Font Family** | **100% `Times New Roman`** across all four OOXML slots (`w:ascii`, `w:hAnsi`, `w:cs`, `w:eastAsia`) in `docDefaults`, `Normal`, and every run. | `FONT-01`: Any non-Times run (such as `Calibri`, `Arial`, `SimSun`, `Microsoft YaHei`, `MS Mincho`) outside equations = `FAIL`. |
| **Ink Palette** | **Pure Black (`#000000`)** for document title, section headings, verbatim reviewer comments, tables, and captions. **Primary Blue (`#002FFE` Royal Blue default via `--blue-theme modern`; `#0070C0` Classic Office Blue optional via `--blue-theme classic`)** for `Response:` label, author reply prose, quote location labels, and italic verbatim quotes. | `COLOR-01` / `COLOR-02`: Lock strictly ONE blue hue per file. Mixing `#002FFE` and `#0070C0`, or using `#0000FF` or red text, = `FAIL`. |
| **Highlights and Shading** | **Zero `<w:highlight>`** tags (no yellow highlights, no residual highlight tags). **Zero paragraph shading** (`<w:pPr>/<w:shd>`, including pasted `#EFEFEF` web-portal banner fills). **Zero table cell shading** (pure white fill only). | `HL-01`, `SHD-01`, `TBL-03`: Any highlight or non-white fill = `FAIL`. |
| **Blank Spacers and Page Breaks** | **Zero consecutive empty spacer paragraphs** (`0` blank `<w:p/>` in generated files). Control vertical rhythm exclusively through real `before`/`after` pt spacing. Start major sections (`Response to Editor`, `Response to Reviewer #N`) with `<w:pageBreakBefore/>`. | `BLANK-01`: `>= 2` consecutive blank paragraphs = `FAIL`. `BLANK-02`: `> 10%` empty paragraphs = `WARN`. |

### 4.2 Complete Semantic Role-to-Typography Table

| Semantic Role | Size (`w:sz`) | Color and Style | Alignment (`w:jc`) | Indents (`L / R / First / Hang`) | Spacing (`Before / After` in pt & dxa) | Line Spacing | Keep / Pagination |
|---|---|---|---|---|---|---|---|
| **Document Title** (`doc_title`) | `12.0 pt` (`24`) | `#000000` Bold | `left` | `0 / 0 / 0 / 0 pt` | `0 / 3.0 pt` (`0 / 60`) | `1.15×` (`276`) | `keepNext` |
| **Manuscript Metadata Lines** (`doc_metadata_line`: `Manuscript ID`, `Title`, `Journal`, `Revision Stage`) | `10.5 pt` (`21`) | `#000000` Bold label + Regular value (*Journal* Italic) | `left` | `0 / 0 / 0 / 0 pt` | `0 / 2.0 pt` (`0 / 8.0 pt` final line) | `1.15×` (`276`) | `keepNext` |
| **Opening Cover Note** (`cover_note_paragraph`) | `10.5 pt` (`21`) | `#000000` Regular | `both` | `0 / 0 / 0 / 0 pt` | `0 / 6.0 pt` (`0 / 120`) | `1.15×` (`276`) | `widowControl` |
| **Major Section Heading** (`section_heading`) | `12.0 pt` (`24`) | `#000000` Bold | `left` | `0 / 0 / 0 / 0 pt` | `12.0 / 6.0 pt` (`240 / 120`) | `1.15×` (`276`) | `keepNext`; `<w:pageBreakBefore/>` between recipients |
| **Subgroup Heading** (`sub_heading`) | `10.5 pt` (`21`) | `#000000` Bold | `left` | `0 / 0 / 0 / 0 pt` | `8.0 / 4.0 pt` (`160 / 80`) | `1.15×` (`276`) | `keepNext` |
| **Verbatim Reviewer Comment** (`reviewer_comment`) | `10.5 pt` (`21`) | `#000000` Bold | `both` | `0 / 0 / 0 / 0 pt` | `9.0 / 4.0 pt` (`180 / 80`) | `1.15×` (`276`) | `keepNext` on final paragraph of comment block only |
| **Response Lead** (`response_lead`) | `10.5 pt` (`21`) | Primary Blue (`#002FFE` or `#0070C0`): Bold inline **`Response: `** + Regular prose | `both` | `0 / 0 / 0 / 0 pt` | `0 / 5.0 pt` (`0 / 100`) | `1.15×` (`276`) | `widowControl` |
| **Response Body** (`response_body`) | `10.5 pt` (`21`) | Primary Blue Regular | `both` | `0 / 0 / 0 / 0 pt` | `0 / 5.0 pt` (`0 / 100`) | `1.15×` (`276`) | `widowControl` |
| **Response Action Bullet** (`response_bullet`) | `10.5 pt` (`21`) | Primary Blue Regular | `both` | `18.0 / 0 / 0 / 12.0 pt` (`360 / 0 / 0 / 240`) | `0 / 4.0 pt` (`0 / 80`) | `1.15×` (`276`) | `widowControl` |
| **Quotation Location Label** (`quote_location_label`) | `10.5 pt` (`21`) | Primary Blue Bold | `left` | `0 / 0 / 0 / 0 pt` | `3.0 / 2.0 pt` (`60 / 40`) | `1.15×` (`276`) | `keepNext` (bound to quote below) |
| **Verbatim Quotation Block** (`verbatim_quote`) | **`9.0 pt` (`18`)** default (`9.5 pt` / `19` accepted; never `< 9.0 pt`) | Primary Blue *Italic*, wrapped in `“...”` | `both` | `18.0 / 9.0 / 0 / 0 pt` (`360 / 180 / 0 / 0`) | `0 / 5.0 pt` (`0 / 100`) | `1.10×` (`264`) | `widowControl` |
| **Table Caption** (`table_caption`) | `10.5 pt` (`21`) | `#000000` Bold label + Regular text | `left` | `0 / 0 / 0 / 0 pt` | `6.0 / 3.0 pt` (`120 / 60`) | `1.10×` (`264`) | `keepNext` |
| **Table Header / Body Cells** | `9.0 pt` (`18`) | `#000000` Bold header / Regular body | `left` text, `center` or `right` numbers | Cell padding `3.0 pt` T/B (`60`), `5.0 pt` L/R (`100`) | `1.0 / 1.0 pt` (`20 / 20`) | `1.05×` (`252`) | `<w:tblHeader/>` on Row 0; `<w:cantSplit/>` on all rows |
| **Table Footnote** (`table_note`) | `9.0 pt` (`18`) | `#000000` Regular | `left` | `0 / 0 / 0 / 0 pt` | `2.0 / 6.0 pt` (`40 / 120`) | `1.05×` (`252`) | `widowControl` |
| **Embedded Figure Paragraph** (`figure_paragraph`) | Native inline image | DrawingML `<w:drawing><wp:inline>` | `center` (or `left`) | `0 / 0 / 0 / 0 pt` | `6.0 / 3.0 pt` (`120 / 60`) | `1.00×` (`240`) | `keepNext` (bound to caption below) |
| **Figure Response Caption** (`figure_caption`) | `10.5 pt` (`21`) | `#000000` Bold label + Regular concise text | `both` | `0 / 0 / 0 / 0 pt` | `0 / 7.0 pt` (`0 / 140`) | `1.10×` (`264`) | `widowControl` |
| **Closing Sign-Off** (`closing_line`) | `10.5 pt` (`21`) | `#000000` Regular | `left` | `0 / 0 / 0 / 0 pt` | `8.0 / 3.0 pt` (`160 / 60`) | `1.15×` (`276`) | `widowControl` |

### 4.3 Three-Line Table and Embedded Figure Engineering Rules

1. **Academic Three-Line Tables** (`Summary of Major Changes` and all response-specific diagnostic tables):
   - **Top outer rule**: `single`, **`1.0 pt` (`w:sz="8"`)**, `#000000` (set on table `top` and Row 0 cell `top`).
   - **Header divider rule (Row 0 bottom)**: `single`, **`0.75 pt` (`w:sz="6"`)**, `#000000` (never place a `none` top border on Row 1, which can overwrite Row 0's bottom border in Word/WPS).
   - **Bottom outer rule (Final row bottom)**: `single`, **`1.0 pt` (`w:sz="8"`)**, `#000000` (set on table `bottom` and final row cell `bottom`).
   - **Vertical and internal body rules**: `left`, `right`, `insideV`, and `insideH` strictly `w:val="none"` (`w:sz="0"`).
   - **Cell fill**: pure white / clear (`shading: "none"`). Zero gray header fills or zebra striping.
   - **Column geometry**: fixed table layout (`w:tblLayout w:type="fixed"`) with exact column widths summing to `content_width_dxa` (`8306 dxa` on A4, `8640 dxa` on Letter).

2. **Embedded Revised Figures (`w:drawing`)**:
   - Embed PNG or JPG/JPEG files via native DrawingML `<w:drawing><wp:inline>` (never legacy VML `<w:pict>`).
   - Lock the exact native pixel aspect ratio (`<a:graphicFrameLocks noChangeAspect="1"/>`; aspect error `<= 0.002`, audited within `±2%`).
   - Default max width `14.0 cm` (hard cap `content_width_emu` = `14.65 cm` on A4), max height `18.5 cm`, centered with `keepNext` binding the image to its caption below.

### 4.4 Real Word Continuous Line-Mapping Protocol

Every line reference in the Response must trace to an actual Microsoft Word render of the **final clean manuscript** after all prose, equation, figure, table, and pagination edits are locked:

1. Open the final clean manuscript `.docx` in Microsoft Word with continuous line numbering active across the whole document.
2. Repaginate and export to PDF with visible continuous line numbers.
3. Verify the rendered line sequence runs continuously from Line `1` to the final line with zero resets or skips.
4. Locate every verbatim Response quotation by unique start and end tokens in the rendered PDF.
5. Format every manuscript location label with a real en dash (`–`, `U+2013`), never an ASCII hyphen:
   - `Revised manuscript, Section 2.4, Lines 164–172:` (or `Revised manuscript, Lines 164–172:`).
6. Format SI excerpts using SI-native section, table, or figure identifiers (`Supplementary Information, Section S2.1:`, `Supplementary Information, Table S3:`). Never attach main-manuscript line numbers to SI text.
7. Synchronize **every** line reference across the entire Response after the final render: formal quotation labels, inline reply mentions, AND the `Summary of Major Changes` table. Updating quotation labels while leaving a summary table stale is a delivery failure.
8. During early Markdown drafting before the final Word render exists, mark pending line numbers explicitly with `[VERIFY: exact line number]`. **Zero** `[VERIFY: ...]` tags may remain at delivery (`HYG-03` = `FAIL`). Never estimate line numbers from paragraph indices, XML node counts, or an older draft.

---

## 5. Delivery Mode Selection and Mutual Reviewer Blindness

Choose the delivery mode that matches the target journal's submission portal before generating `.docx` files.

### 5.1 Mode 1: Standalone Per-Reviewer Isolated Files (Default for Mutually Blind / Separate-Upload Portals)

Use Mode 1 whenever the submission portal provides separate response slots per referee, enforces strict mutually blind peer review (such as Nature Portfolio and many multidisciplinary journals), or has not yet specified a single combined upload.

- **Deliverable Set**:
  - `Response_to_Editor.docx` *(optional, Editor-facing only)*: concise synthesis of major revisions plus transparent, neutral resolution of any conflicting reviewer requests or declined out-of-scope demands.
  - `Response_to_Reviewer_1.docx`
  - `Response_to_Reviewer_2.docx`
  - `Response_to_Reviewer_N.docx`
- **Strict Mutual Blindness Gate (`--isolated-reviewer`, `ISO-01` = `FAIL`)**:
  - Inside `Response_to_Reviewer_k.docx`, NEVER mention any other reviewer (`Reviewer 2`, `Referee 1`, `the other reviewer`, `another referee`, `both reviewers`, `all reviewers`, `R2.1`, or another referee's recommendation or comment).
  - If a `Summary of Major Changes` table is included inside `Response_to_Reviewer_k.docx`, list only changes relevant to Reviewer `k` and omit any column referencing other reviewers.
  - Keep cross-reviewer reconciliation strictly inside the Revision Cover Letter (Editor-only mode) or `Response_to_Editor.docx`.

### 5.2 Mode 2: Single Compiled Word Document (Single-Upload Portals)

Use Mode 2 when the journal submission system requires **one combined `Response_to_Reviewers.docx`** file containing all replies.

- **Canonical Top-to-Bottom Sequence**:
  1. **Document Title and Subtitle (`12.0 pt` Bold Black, unshaded)**:
     - Line 1: `Point-by-Point Response to Reviewers`
     - Line 2: `Manuscript ID: Full Revised Manuscript Title`
  2. **Brief Opening Cover Note (`10.5 pt` Regular Black, optional when a standalone Revision Cover Letter is uploaded separately)**:
     - Calm 1–2 paragraph transmittal note thanking the editor and reviewers once, summarizing concrete conceptual, analytical, and visual revisions, and optionally listing the synchronized revision file package.
  3. **`Summary of Major Changes` Three-Line Table** *(strongly recommended for Major Revisions with `>= 6` substantive comments)*:
     - `12.0 pt` Bold Black heading `Summary of Major Changes`.
     - Compact 4-column three-line table (`1.0 pt` top/bottom, `0.75 pt` header divider, white fill):
       `Change | Location in revised manuscript | Motivated by | Evidence in this response`
     - Revalidate every line range in this table after the final clean manuscript Word render.
  4. **`Response to Editor`** *(preceded by `<w:pageBreakBefore/>`, included whenever the handling Editor gave substantive technical or editorial instructions beyond standard decision boilerplate)*.
  5. **`Response to Reviewer #1`** *(preceded by `<w:pageBreakBefore/>`)*: verbatim general comments (if any) followed by all numbered comments paired with calibrated Primary Blue responses.
  6. **`Response to Reviewer #2` ... `Response to Reviewer #N`** *(each preceded by `<w:pageBreakBefore/>`)*.
- **Self-Contained Reply Rule in Combined Mode**: Even inside a single file, keep every reviewer's replies self-contained and anchored directly to manuscript lines and quotations rather than telling Reviewer #2 to read Reviewer #1's reply (`See our response to Reviewer #1 above`). Never copy-paste a reply tailored to one reviewer's concern under a different reviewer's comment.

---

## 6. Scientific Boundaries, Anti-Accretion Discipline, and Stance Hygiene

### 6.1 Bidirectional Stance Balance (Avoiding Both Cliffs)

| Failure Mode | Prohibited Patterns (`FAIL` / `WARN`) | Calibrated V1.0 Standard |
|---|---|---|
| **Left Cliff: Submissive Over-Defense** | `we sincerely apologize`, `sorry`, `regrettably`, `unfortunately`, `embarrassing mistake`, `fatal flaw`, `greatly improved our manuscript` spam, `brilliant/invaluable/very insightful comment`, `deeply grateful`, `100% right`, stacked hedges (`may potentially`, `might possibly`), negative openings (`We do not claim that...`), repeating thank-you openers on `> 50%` of replies | Thank the editor and reviewers once in the opening note; open individual comments with direct factual uptake (`We checked...`, `We agree that...`, `We revised...`); state empirical boundaries positively and concisely. |
| **Right Cliff: Blind Pushback and Overclaiming** | Hostile rebukes (`the reviewer is wrong`, `the reviewer missed`, `as clearly stated in our original`), non-scientific excuses (`lack of funding`, `limited time`, `budget constraints`, `too expensive`, `tight deadline`, `graduation deadline`), empty replies (`Done.`, `Revised accordingly.`), causal absolutes (`proves that`, `conclusively demonstrates`, `universal law`), or unanchored pushback lacking data, scope, or citations | Ground every Tier 3 pushback in exact manuscript evidence, quantitative sensitivity benchmarks, study-design scope, or peer-reviewed precedent. Keep verb strength locked strictly to the manuscript's evidence tier. |

### 6.2 Anti-Accretion Manuscript Discipline

Keep the Response thorough while keeping the revised manuscript lean and readable for future readers who never see the peer-review thread:

1. **Strict 4-Step Manuscript Edit Priority**:
   - **Step 1: Replace in place (0 net word growth)**, swapping an overclaiming verb or vague phrase for a calibrated verb or exact scope boundary.
   - **Step 2: Compress while clarifying (neutral or negative growth)**, trimming redundant phrasing in the same paragraph to pay for newly added precision.
   - **Step 3: Relocate robustness checks to Methods or SI**, giving full diagnostic numbers in the Response and full tables in SI while placing at most one concise pointer clause in main text.
   - **Step 4: Minimal surgical addition (last resort)**, adding a new sentence only when correcting a headline result, ruling out a major alternative explanation, or stating a core boundary once in Discussion Limitations.
2. **Expansion Budget**: Aim for `<= +8%` net main-text growth during major revision (`+12%` warning; `> +20%` mandatory re-compression).
3. **Zero Reviewer-Patch Wording Inside Manuscript Quotations**: Never write `As requested by the reviewer`, `In response to Reviewer 1`, or `We have now added` inside manuscript text.

### 6.3 Scientific Inference Ceiling and Mechanism Separation

- **Strict Inference Ceiling**: Response explanations must never exceed the inference supported by the final clean manuscript. Do not convert categorical sampling dates into continuous temporal mechanisms, turn package comparisons into isolated component or synergy claims without factorial design, generalize named study locations into replicated regional classes, convert short-term trial periods into long-term persistence, or claim unmeasured hydrological, chemical, or microbial processes were demonstrated.
- **Three-Layer Mechanism Separation**: Whenever a comment asks about underlying processes, separate explicitly:
  1. **Measured evidence**: variables and contrasts directly observed in the dataset;
  2. **Design-supported inference**: conclusions permitted by the sampling or experimental structure;
  3. **Literature context**: plausible processes reported in published studies, phrased explicitly with `provides plausible context`, `is consistent with`, or `was not measured directly in this study`.

### 6.4 Prose, Code, and Punctuation Hygiene

Enforce zero tolerance in all author-written prose, tables, and captions for:
- **Internal codes and underscore strings** (`HYG-02`): no `snake_case` column names (`runoff_mm`, `soc_g_kg`, `site_class`), no internal option/model/version tags (`OptionB`, `Model 1`, `Package B`, `Scenario A`, `gate_v06`, `v04`, `P001`), and no AI prompt or agent workflow jargon. Replace every code string with plain physical terminology (for example, `soil organic carbon concentration` instead of `soc_g_kg`).
- **Informal contractions** (`HYG-01`): expand `don't`, `it's`, `can't`, `we've`, and all contractions to formal academic English.
- **Unresolved placeholders and local paths** (`HYG-03`, `PRIV-01`): zero `TBD`, `TODO`, `XXXX`, `[VERIFY ...]`, `[INSERT ...]`, raw `{...}` editing braces, or local drive paths.
- **Micro-typography leaks** (`HYG-04`): zero CJK characters or full-width punctuation (`（）`), zero em dashes (`U+2014`) inserting clauses, zero `point-to-point` typos (always `point-by-point`), and real en dashes (`–`) in numeric and line ranges (`Lines 164–172`).

---

## 7. Complete Delivery Gate and QA Verification Checklist

### 7.1 Automated Dual-Gate Command (`scripts/audit_correspondence.py`)

Run the bundled zero-dependency auditor on every generated `.docx` (and optionally on the Markdown draft before building Word):

```bash
# Combined single-file Response to Reviewers:
python scripts/audit_correspondence.py \
  --mode response_to_reviewers \
  --blue-theme modern \
  Response_to_Reviewers.docx

# Standalone mutually blind per-reviewer file (example for Reviewer 1):
python scripts/audit_correspondence.py \
  --mode response_to_reviewers \
  --blue-theme modern \
  --isolated-reviewer \
  --reviewer-num 1 \
  Response_to_Reviewer_1.docx
```

Verify `STATUS: READY` (`FAIL = 0`, `WARN = 0`), or `PASS_WITH_WARNINGS` only when every remaining `WARN` is explicitly reviewed and justified.

### 7.2 Mandatory Pre-Delivery Gate Checklist

Every item below must pass (`FAIL = 0`) before calling any Response complete:

| Gate Area | Exact Verification Criterion | Rule ID / Audit Artifact |
|---|---|---|
| **1. OOXML Clean State** | Track Changes OFF (`<w:trackRevisions>` absent), **`0` `<w:ins>`/`<w:del>` revisions**, **`0` Word comments** (`word/comments.xml` absent), well-formed ZIP/XML opening cleanly in Microsoft Word without repair prompts. | `XML-01`, `XML-02`, `XML-03` |
| **2. Typography & Color Lock** | 100% `Times New Roman` (all 4 slots), strict `12.0 / 10.5 / 9.0 pt` ladder (`9.5 pt` optional quote size; never `< 9.0 pt`), `#000000` Bold comments vs single locked Primary Blue (`#002FFE` or `#0070C0`) responses and italic quotes, **`0` yellow or colored highlights**, **`0` paragraph shading**, **`0` consecutive blank paragraphs**. | `FONT-01..02`, `SIZE-01`, `COLOR-01..02`, `HL-01`, `SHD-01`, `BLANK-01..02`, `PAGE-01..02` |
| **3. Three-Line Tables & Figures** | Every table has `1.0 pt` (`sz="8"`) top/bottom rules, `0.75 pt` (`sz="6"`) header divider, zero vertical or internal body rules, pure white fill. Every inline figure is valid PNG/JPG, aspect-locked (`<= 2%` drift), within page width, and legible at 100% zoom. | `TBL-01..04`, `IMG-01`, Visual Evidence Map |
| **4. Verbatim Reviewer Integrity** | Comment count, numbering, order, and wording match the authoritative decision letter 100% verbatim; zero merged or truncated reviewer blocks; `Response:` cleanly separates each reply. | `STRUCT-01`, Reviewer-Block Integrity Check |
| **5. Quotation & Line-Number Exactness** | Every quotation block matches the final clean manuscript or SI character-for-character (`ExactMatch = YES`). Every `Lines X–Y` reference (including inline mentions and `Summary of Major Changes`) matches the final Word continuous line-numbered PDF (`100% PASS`) using en dashes (`–`). | Quotation Audit, Line-Reference Audit, `HYG-04` |
| **6. Claim, Numeric & Boundary Fidelity** | Every author claim traces to the frozen manuscript, SI, or analysis (`Supported = YES`). Every number, unit, CI, p value, and sample size matches frozen sources (`0` mismatches). Zero scientific-boundary or inference-ceiling violations. | Claim-to-Evidence Audit, Numeric Audit |
| **7. Stance, Hygiene & Mutual Blindness** | Zero apologies (`STANCE-01`), zero flattery spam (`STANCE-02`), zero AI hype (`STANCE-03`), zero non-scientific time/funding excuses (`STANCE-04`), zero hostile rebukes or empty replies (`STANCE-05`), zero contractions/underscores/internal codes/placeholders/local paths (`HYG-01..04`, `PRIV-01`), and zero cross-reviewer leaks when `--isolated-reviewer` is active (`ISO-01`). | `STANCE-01..05`, `HYG-01..04`, `PRIV-01`, `ISO-01` |
| **8. Visual Render & Frozen-Source Integrity** | Full Word/PDF visual page inspection confirms zero orphaned headings, zero split `Response:` or quotation labels, zero split figures/captions, zero overflowing tables, and zero blank pages. SHA-256 hashes of frozen manuscript and SI files remain unchanged. | Word Render QA, SHA-256 Source Hash Check |

### 7.3 Bounded Delivery Verdict

Close every Response production run with a concise QA summary reporting final file paths, page and author-prose word counts, automated audit totals (`FAIL` / `WARN`), visual insertion counts, frozen-source hash status, and one bounded verdict:

- **`RESPONSE PASS: READY FOR AUTHOR READ-THROUGH`**: all mandatory gates pass with `FAIL = 0` and zero unresolved evidence gaps.
- **`RESPONSE NEEDS SPECIFIC FIXES`**: one or more `FAIL` rules or evidence gaps remain; list the exact comment ID, defect, and required fix clearly.
