# Operational Handbook: Point-by-Point Response to Reviewers

This reference manual defines the complete operational standard for planning, triaging, drafting, verifying, and auditing Point-by-Point Responses to Reviewers in `bopeng-coverletter-and-response` (V1.1). Every typography, layout, color, table, image, and automated audit parameter is governed by [`typography_and_layout_spec.md`](typography_and_layout_spec.md).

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

> **Exhaustive Strict-Archive Floor (Optional Author Override)**: Whenever the author explicitly requests the strict exhaustive archive floor from `bopeng-manuscript-formatting-and-rules` (`evidence-rich-response-to-reviewers`), enforce all three higher minimums: **Level A** `8–15` sentences + `>= 5` complete quote blocks; **Level B** `6–10` sentences + `>= 3` complete quote blocks; **Level C** `3–6` sentences + `1` complete quote block.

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

## 4. Typography Authority & Automated Word Continuous Line-Mapping

### 4.1 Visual, Typography, Three-Line Table & Inline Figure Authority
All OOXML geometry, `Times New Roman` 4-slot lock, `12.0 / 10.5 / 9.0 pt` role ladder, monochrome `#000000` vs single locked Primary Blue (`#002FFE` modern / `#0070C0` classic) ink assignments, `1.0 pt / 0.75 pt` pure-white three-line table borders, and aspect-locked DrawingML inline image rules live exclusively in [`typography_and_layout_spec.md`](typography_and_layout_spec.md) (§1, §3–§7). Zero highlights, zero `#EFEFEF` or cell shading, zero consecutive blank paragraphs, and zero comments/tracked changes are enforced automatically by `scripts/audit_correspondence.py`.

### 4.2 Automated Real Word Continuous Line-Mapping Protocol (`map_manuscript_lines.py`)

Every line reference in the Response must trace to an actual Microsoft Word continuous-line render of the **final clean manuscript** after all prose, equation, figure, table, and pagination edits are locked:

1. **Automated Extraction & Backfill (Windows with Microsoft Word)**: Run `scripts/map_manuscript_lines.py --response-json draft.json --manuscript-docx final_clean.docx --export-tsv lines.tsv --export-pdf final_clean_numbered.pdf --out-json verified.json`. Internally, `scripts/export_word_lines.ps1` copies the manuscript to a temp file (source stays untouched), activates continuous numbering (`RestartMode = 0` / `wdRestartContinuous`, `CountBy = 1`), exports the matching visual PDF, and records every main-story rendered line (`body`, `table`, `suppressed`) with paragraph IDs.
2. **Cross-Platform / Pre-Exported Mode (Linux / macOS / CI)**: Supply an exported TSV or numbered-line text file via `--line-map lines.tsv`.
3. **Strict Verbatim Verification Rules**:
   - Identical surface normalization runs on both sides (Unicode NFC, whitespace collapse, builder markup `**/*/*^{}/_{}`, straight/curly quotes, NBSP, soft hyphen, Unicode superscript/subscript digits, and `U+2011`/`U+2212`). Case, numbers, punctuation, and en dash (`–`) vs hyphen (`-`) stay strict.
   - Line-break hyphenation (`cross-\nvalidation` and soft-broken `hydro-\nlogical`) is accepted only when uniquely matched.
   - Explicit `[...]` or `[…]` omissions require `>= 6` words per segment, a unique opening segment, ordered match, and span `<= 2` adjacent paragraphs; unbracketed `...` is matched literally.
   - Text inside tables or suppressed-line blocks is flagged `NOT_LINE_NUMBERED` (cite by `Table X`, never `Lines X–Y`).
   - SI anchors (`Supplementary Information, Section S2.1:`, `Table S3:`) are skipped (`SKIPPED_SI`); attaching main-text `Lines` to an SI anchor fails (`SI_LINE_NUMBER_FORBIDDEN`).
4. **En-Dash Formatting & Synchronization**: Verified locations emit `Line N` or `Lines X–Y` (real en dash `U+2013`), preserving section prefixes (`Revised manuscript, Section 2.4, Lines 164–172:`). Exact unambiguous old->new line ranges are synchronized across author prose and `summary_of_major_changes` automatically; any unmatched inline `Lines X–Y` mention triggers a warning rather than guessing.
5. **Pre-Delivery Check-Only Gate**: Run `scripts/map_manuscript_lines.py --response-json verified.json --line-map lines.tsv --check-only` and confirm exit code `0` (`STATUS: READY`, `failed=0`, `stale=0`). Zero `[VERIFY: ...]` tags may remain at delivery (`HYG-03` = `FAIL`). Never estimate line numbers from XML counts or older drafts.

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

## 7. Complete Delivery Gate and QA Verification

### 7.1 Automated Gates (`map_manuscript_lines.py` & `audit_correspondence.py`)
Run both deterministic gates documented in `SKILL.md` Stage 5:
1. `scripts/map_manuscript_lines.py --response-json <final.json> --line-map <lines.tsv> --check-only` -> `STATUS: READY` (`failed=0`, `stale=0`).
2. `scripts/audit_correspondence.py --mode response_to_reviewers <file.docx> --blue-theme <modern|classic>` (adding `--isolated-reviewer --reviewer-num <N>` for standalone per-reviewer files) -> `STATUS: READY` (`FAIL=0, WARN=0`) across all OOXML, table, image, stance, hygiene, and blindness rules in [`typography_and_layout_spec.md`](typography_and_layout_spec.md) §8.

### 7.2 Non-Automated Evidence & Visual Verification Gates

| Gate Area | Exact Human / Source Verification Criterion |
|---|---|
| **1. Verbatim Reviewer Integrity** | Comment count, numbering, order, and wording match the authoritative decision email 100% verbatim; zero merged or truncated reviewer blocks. |
| **2. Claim, Numeric & Boundary Fidelity** | Every author claim traces to the frozen manuscript, SI, or analysis (`Supported = YES`). Every number, unit, CI, p value, and sample size matches frozen sources (`0` mismatches), with zero inference-ceiling violations. |
| **3. Visual Render & Pagination** | Full Word/PDF visual inspection confirms zero orphaned headings, zero split `Response:` or quotation labels, zero split figures/captions, zero overflowing tables, legible figure text at 100% zoom, and zero blank pages. |
| **4. Frozen-Source Hash Parity** | SHA-256 hashes of the frozen clean manuscript and SI files remain unchanged throughout Phase B. |

### 7.3 Bounded Delivery Verdict

Close every Response production run with a concise QA summary reporting final file paths, page and author-prose word counts, automated audit totals (`FAIL` / `WARN`), visual insertion counts, frozen-source hash status, and one bounded verdict:

- **`RESPONSE PASS: READY FOR AUTHOR READ-THROUGH`**: all mandatory gates pass with `FAIL = 0` and zero unresolved evidence gaps.
- **`RESPONSE NEEDS SPECIFIC FIXES`**: one or more `FAIL` rules or evidence gaps remain; list the exact comment ID, defect, and required fix clearly.
