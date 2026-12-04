# Revision Cover Letter Operational Manual (`bopeng-coverletter-and-response` V1.0)

> **Mode**: `--mode revision_cover_letter` (auditor tier option: `--revision-tier auto | concise | major | resubmission`)  
> **Typography & OOXML Authority**: See [`typography_and_layout_spec.md`](typography_and_layout_spec.md) for every exact twip, half-point, spacing, alignment, and package-hygiene specification.  
> **Stance Harmonization**: Calibrated to `calibrated-scientific-defense` (Bidirectional Two-Cliff Balance, 4-Tier Triage, Anti-Accretion Discipline, and Mutual Reviewer Blindness).

---

## 1. Operational Layout Snapshot & Vertical Page Discipline

### 1.1 Locked Format Summary (Synced with `typography_and_layout_spec.md`)

- **Page Setup**: A4 Portrait (`595.3 × 841.9 pt`, `11906 × 16838 dxa`), Top/Bottom margins `72.0 pt` (`2.54 cm`, `1440 dxa`), Left/Right margins `90.0 pt` (`3.175 cm`, `1800 dxa`), Header/Footer `36.0 pt` (`1.27 cm`, `720 dxa`), both empty on 1-page letters (`--paper letter` available if required by a US journal).
- **Typography**: `100%` `Times New Roman`, **`12.0 pt` (`w:sz="24"`)** uniform across every paragraph and `docDefaults` / `Normal`. Pure monochrome `#000000` throughout (emails in plain black non-underlined text). **Bold** on Manuscript ID/Title banner, numbered item topical anchors, and corresponding author name; *Italic* on every occurrence of *Journal Names* and scientific binomials.
- **Eliminated Legacy Artifacts**: Zero `#EFEFEF` web-portal paragraph shading (`SHD-01`), zero highlights (`HL-01`), zero empty spacer paragraphs (`BLANK-01`/`BLANK-02`), zero legacy `21.0 pt` first-line indents (`first = 0.0 pt` everywhere), zero tables, zero embedded images, zero comments, zero tracked changes.
- **Spacing, Alignment & Hanging Indents**:
  - `manuscript_banner` (`after = 3.0 pt`, `60 dxa`, `keepNext=true`) and `manuscript_title_banner` (`after = 9.0 pt`, `180 dxa`, `keepNext=true`): `left`-aligned, Bold.
  - `date_line` (standard in Tier 3; omitted by default in Tier 1 & Tier 2) and `salutation`: `left`-aligned, `after = 7.0 pt` (`140 dxa`).
  - `body_paragraph` and `file_manifest_paragraph`: justified (`both`), `1.15×` (`276`) line spacing, `after = 7.0 pt` (`140 dxa`), `0.0 pt` indent.
  - `change_list_item` (Tier 2 & Tier 3): justified (`both`), `after = 5.0 pt` (`100 dxa`), `left = 18.0 pt` (`360 dxa`), `hanging = 18.0 pt` (`360 dxa`), explicit typed numbering (`1. `, `2. `, `3. `) with **Bold** topical lead-in (avoid fragile `<w:numPr>` auto-lists).
  - `closing_line` (`Yours sincerely,`): `left`-aligned, `before = 5.0 pt` (`100 dxa`), `after = 5.0 pt` (`100 dxa`), `keepNext=true`.
  - `signature_name` (**Bold**) & `signature_line` (Regular): `left`-aligned, `1.10×` (`264`) line spacing, `after = 1.0 pt` (`20 dxa`), `keepNext=true` on all lines except the final line.

### 1.2 One-Page Vertical Budget & Overflow Rule

On A4 (`72/90 pt` margins, printable height `697.9 pt`, `12.0 pt` at `1.15×` = `~44` lines max per page):
- **Tier 1 (`150–220` words)**: Occupies `~55–70%` of Page 1: strictly **1 page**.
- **Tier 2 (`260–380` words)**: Occupies `~80–96%` of Page 1: **1-page target**. If a dense major-revision letter pushes only the signature block onto Page 2, **trim 20–35 words of prose** rather than breaking the `12.0 pt` font or `72/90 pt` margin contract.
- **Tier 3 (`280–450` words)**: `1` page preferred; if `> 390` words, flow cleanly onto Page 2 with `>= 4` lines of body text above the intact signature block (never orphan a 3-line signature alone on Page 2) and optionally enable a quiet right-aligned `10.0 pt` Times New Roman page number in the footer.

---

## 2. Three-Tier Revision Architecture & Automatic Routing

Classify every revision cover letter deterministically into one of **three tiers** (with three sub-modes under Tier 3) before drafting:

### 2.1 Tier Routing Decision Tree

```text
Revision / Editorial Decision Context?
├── Minor revision, R2/R3 clean-up, technical check, or purely editorial edits
│   └── TIER 1: Concise Minor / Clean Revision (150–220 words, strictly 1 page)
├── Major revision (R1 or heavy R2) with methodological, statistical, framing,
│   or scope revisions, or any declined Tier 3 request
│   └── TIER 2: Substantive Major Revision Summary (260–380 words, 1-page target)
│       ├── Editor-only portal slot (default when conflicts/pushbacks exist) -> Mode B (`Dear Editor,`)
│       └── Shared reviewer-visible cover-letter slot -> Mode A (`Dear Editor and Reviewers,`, zero cross-reviewer text)
└── Post-rejection or cross-journal correspondence (Mode B Editor-Only MANDATORY)
    ├── Resubmission after rejection to same journal -> TIER 3A (280–430 words)
    ├── Journal cascade / transfer submission -> TIER 3B (280–390 words)
    └── Formal editorial appeal of rejection decision -> TIER 3C (300–450 words)
```

### 2.2 Tier Comparison Matrix

| Tier | Mode Name | Target Word Count | Audit Pass Band (`BUDGET-01`) | Page Target | Audience Mode | Core Purpose |
|---|---|---|---|---|---|---|
| **Tier 1** | **Concise Minor / Clean Revision** | **`150–220` words** | `120–250` words | Strictly `1` page | Mode A or Mode B | Fast editorial transmittal for straightforward revisions with verified file-package inventory. |
| **Tier 2** | **Substantive Major Revision** | **`260–380` words** | `220–450` words | `1` page target (`<= 1.5` p max) | Mode B default (Mode A only if clean & blind) | 60-second executive synthesis for a busy handling editor covering Manuscript ID, Title, 3–5 major scientific changes, and verified deliverables. |
| **Tier 3A** | **Resubmission After Rejection (Same Journal)** | **`280–430` words** | `220–450` words | `1`–`1.5` pages | Mode B mandatory | Transparently cites prior ID/decision date and maps decisive methodological upgrades to prior rejection causes. |
| **Tier 3B** | **Journal Transfer / Cascade** | **`280–390` words** | `220–450` words | `1`–`1.5` pages | Mode B mandatory | Explains scope fit to the receiving journal, summarizes pre-transfer improvements from prior reviews, and discloses enclosed review history. |
| **Tier 3C** | **Formal Editorial Appeal / Rebuttal** | **`300–450` words** | `220–450` words (`451–550` warn) | `1`–`1.5` pages | Mode B mandatory | Respectfully contests verifiable factual or methodological errors using concrete data/section anchors: never subjective novelty complaints. |

---

## 3. Tier-by-Tier Operational Blueprints

### 3.1 Tier 1: Concise Minor / Clean Revision (`150–220` words, Strictly 1 Page)

1. **Bold Header Banner**: Clean `[MANUSCRIPT-ID]: [Full Manuscript Title]` (single line) or 2-line `Re: Revision of Manuscript [MANUSCRIPT-ID]` + `[Full Manuscript Title]`. Zero shading, zero stray trailing punctuation.
2. **Salutation**: `Dear Editor,` / `Dear Dr. [Surname],` (editor-only slot) or `Dear Editor and Reviewers,` (shared slot).
3. **Opening Gratitude & Revision Confirmation (`25–45` words)**: One restrained sentence thanking the editor and reviewers for constructive evaluation and confirming that every comment has been addressed across the text, figures, and supplementary files. Add a factual English-editing sentence **only** if genuine third-party or colleague editing was actually performed (never insert as boilerplate).
4. **Verified File Package Inventory (`40–65` words)**: Compact inline `1)`–`N)` enumeration synchronized 1-to-1 with actual files on disk (e.g., `1) highlights; 2) graphical abstract; 3) revised manuscript (clean copy); 4) revised manuscript with tracked changes; 5) updated figure files and supplementary tables; and 6) point-by-point response to the reviewers' comments (submitted as a separate file).`).
   - **Phantom-Pointer Rule (`STRUCT-01`)**: Never write `(attached below)` unless the point-by-point responses are literally appended inside the exact same `.docx`.
   - **Spelling Rule (`HYG-04`)**: Always write `point-by-point` (never `point-to-point`) and plural possessive `reviewers' comments` when addressing plural reviewers.
5. **Unchanged Declarations & Calm Reconsideration Close (`25–40` words)**: One sentence confirming co-author approval and unchanged authorship/funding/competing-interest declarations, followed by a calm reconsideration request naming `*Target Journal Name*` in *italics* (zero `timely and exciting` hype).
6. **Clean Signature Block**: `Yours sincerely,`, corresponding author name(s) (Bold), `On behalf of all authors`, full affiliation with city/postal code/country, `E-mail: ...` (optional `Tel: ` with single space after colon; omit `Fax:` by default).

### 3.2 Tier 2: Substantive Major Revision (`260–380` words, 1-Page Target)

Engineered so a handling editor grasps every substantive upgrade in under 60 seconds:

1. **2-Line Bold Header Banner**:
   - Line 1 (`manuscript_banner`): `Re: Revision of Manuscript [MANUSCRIPT-ID]`
   - Line 2 (`manuscript_title_banner`): `[Full Revised Manuscript Title]`
2. **Audience-Matched Salutation**: `Dear Editor,` or `Dear Dr. [Editor Surname],` (Mode B default when conflicts or Tier 3 pushbacks exist); `Dear Editor and Reviewers,` (Mode A only when shared with reviewers and 100% blind).
3. **Opening Decision Anchor (`30–45` words)**: Plain gratitude for careful, constructive evaluation; explicit resubmission to `*Target Journal Name*` with coordinated updates across manuscript, figures, tables, and Supplementary Information.
4. **Itemized Summary of Major Substantive Revisions (`130–210` words, `3–5` numbered items)**:
   - Each item uses a **Bold topical lead-in** (`change_list_item`, `18.0 pt` hanging indent) followed by `1–2` factual sentences naming what changed, what primary evidence/finding stands, and what ambiguity or unsupported claim was tightened or removed:
     - `1. **Conceptual framing and inference scope.** ...`
     - `2. **Experimental unit and statistical modeling.** ...`
     - `3. **Primary estimands and sensitivity accounting.** ...`
     - `4. **Empirical boundaries and removal of unsupported claims.** ...`
   - *Rule*: Group changes thematically by scientific substance; never list minor typo corrections or paste raw comment numbers.
5. **Optional Mode B Editor-Only Triage Note (`25–55` words; STRICTLY OMITTED IN MODE A)**:
   - Include **only** when (a) two reviewers issued conflicting instructions reconciled via sensitivity testing, or (b) the authors calmly declined an out-of-scope Tier 3 request on study-design grounds. Frame neutrally without naming reviewers defensively or offering time/funding excuses.
6. **File Package Inventory, Declarations & Calm Reconsideration Close (`45–65` words)**:
   - Confirm exact uploaded deliverables: **clean revised manuscript**, **revised manuscript with tracked changes**, **point-by-point response letter(s)**, and updated figures/supplementary tables.
   - Confirm all authors approved the revision and declarations remain unchanged (or disclose and justify any authorship change explicitly).
   - Close with calm reconsideration wording naming `*Target Journal Name*` in *italics*.
7. **Clean Signature Block**: Standardized corresponding-author stack (`On behalf of all authors`, full affiliation + country, plain black `E-mail:`).

### 3.3 Tier 3: Resubmission, Transfer & Appeal (`280–450` words, Mode B Editor-Only Mandatory)

All Tier 3 letters MUST use **Mode B (`Dear Editor,` or `Dear Dr. [Surname],`)** and include a left-aligned **Date line** (`date_line`) beneath the 2-line bold banner:

- **Tier 3A: Resubmission After Rejection to Same Journal (`280–430` words)**:
  1. Banner: `Re: Resubmission of Revised Manuscript (Formerly [PRIOR-ID])` / `[Full Manuscript Title]` + Date line.
  2. Transparent Prior-Decision Anchor: Cite prior Manuscript ID, decision date, and invitation or basis for resubmission (never conceal a prior rejection).
  3. Numbered Decisive Upgrades (`3–4` bold-anchored items): Map directly to the primary technical causes of the prior rejection (added validation data, corrected statistical structure, recalibrated inference bounds) with concrete quantitative outcomes.
  4. Package Inventory & Originality Declarations: Confirm clean revised manuscript, tracked comparison copy (if requested), standalone point-by-point response to all prior comments, originality, no simultaneous submission, co-author approval, and competing interests.
  5. Calm Reconsideration Close + Signature Block.
- **Tier 3B: Journal Transfer / Cascade Cover Letter (`280–390` words)**:
  1. Banner: `Re: Transfer Submission to [Target Journal Name] (Prior Manuscript [PRIOR-ID])` / `[Full Manuscript Title]` + Date line.
  2. Scope-Fit & Transfer Context (`45–65` words): Disclose transfer from `*Prior Journal Name*` (cascade offer or author-initiated) and explain factually in 1–2 sentences why the empirical focus and methods directly serve `*Target Journal Name*`.
  3. Numbered Pre-Transfer Improvements (`2–4` bold-anchored items): Highlight concrete revisions already implemented from prior peer reviews so the receiving editor sees immediate value.
  4. Review-History Disclosure & Declarations: State explicitly whether prior peer-review reports and point-by-point responses are enclosed; include full originality, exclusivity, co-author approval, and competing-interest declarations.
  5. Calm Submission Close + Signature Block.
- **Tier 3C: Formal Editorial Appeal / Reconsideration (`300–450` words)**:
  1. Banner: `Re: Request for Editorial Reconsideration of Manuscript [MANUSCRIPT-ID]` / `[Full Manuscript Title]` + Date line.
  2. Salutation: `Dear Dr. [Editor-in-Chief / Handling Editor Surname],` (or `Dear Editor-in-Chief,`).
  3. Measured Purpose Statement (`35–50` words): Respectfully request reconsideration of the decision dated `[Date]` strictly on verifiable factual or methodological misunderstandings rather than subjective priority disagreements.
  4. Numbered Forensic Grounds (`1–3` bold-anchored items max): Each point isolates (a) the exact technical premise in the decision letter, (b) verifiable counter-evidence already inside the manuscript (exact Methods section, line range, table, or equation), and (c) the minimal clarifying revision offered upon invitation.
  5. Respectful Close + Signature Block: Acknowledge editorial discretion explicitly and offer to upload revised files upon invitation.

**Zero-Fabrication Halt Rule**: Never invent Manuscript IDs, editor names, decision dates, file inventories, language-editing services, updated numbers, or contact details. Flag any missing input explicitly (`[VERIFY: ...]`) in draft review and resolve every tag (`HYG-03` = `0` unresolved placeholders) before final `.docx` build.

---

## 4. Audience Blindness, Calibrated Tone & Anti-Leak Rules

### 4.1 Audience Visibility & Cross-Reviewer Blindness Protocol

Declare `audience_mode` explicitly before drafting because journal portals differ on whether cover letters are visible to reviewers:

1. **Mode B: `editor_only` (Default for Tier 2 with conflicts/pushbacks; MANDATORY for Tier 3A/3B/3C)**:
   - *Salutation*: `Dear Editor,` or `Dear Dr. [Surname],`.
   - *Cross-Reviewer Synthesis*: Permitted only when strictly useful for editorial governance (explaining how conflicting methodological requests were resolved or why a Tier 3 out-of-scope demand was declined). Never paste a Mode B cover letter into a reviewer-facing Response to Reviewers `.docx`.
   - *Stance Audit Command*: `defense_stance_audit.py --mode response <file> --allow-cross-reviewer`.
2. **Mode A: `joint_editor_and_reviewers` (Tier 1 and clean Tier 2 when portal exposes Cover Letter to reviewers)**:
   - *Salutation*: `Dear Editor and Reviewers,`.
   - *Hard Blindness Guard*: Zero mentions of `Reviewer 1`, `Reviewer 2`, `the other reviewer`, `another referee`, conflicting reviewer requests, or reviewer recommendations. Even phrases like `"all reviewers"` or `"both reviewers"` trigger automated blindness alerts (`CROSS_REVIEWER_LEAK` / `ISO-01`): write `"the reviewers' comments"`, `"reviewer comments"`, or `"every comment raised during review"` instead.
   - *Stance Audit Command*: `defense_stance_audit.py --mode response <file>` (cross-reviewer guard ENABLED).

### 4.2 Bidirectional Tone Calibration (Avoiding Both Cliffs)

| Failure Mode | Strictly Banned Expressions | Calibrated Peer-Level Principle |
|---|---|---|
| **Left Cliff: Submissive Groveling & Flattery** | `We sincerely apologize`, `deeply sorry`, `regrettably`, `unfortunately`, `greatly improved our manuscript`, `tremendously strengthened`, `deeply grateful`, `brilliant/invaluable comments`, `timely and exciting`, stacked hedges (`may potentially possibly`), negative disclaimers (`We do not claim that...`) | Express one plain, sincere thank-you (`Thank you for your careful and constructive evaluation.`), report concrete corrections directly (`We corrected...`, `We clarified...`, `We bounded...`), and state applicability affirmatively. |
| **Right Cliff: Combative Pushback & Overclaiming** | `The reviewer misunderstood/missed`, `as clearly stated in our original`, `completely unnecessary`, `proves conclusively`, `universal/unprecedented`, non-scientific excuses (`lack of funding`, `time constraints`, `graduation deadline`), hollow `All comments revised accordingly` with no substantive detail | State study design, empirical scope, and verification checks neutrally; align claim verbs to actual evidence; confirm exact substantive revisions and uploaded files. |

### 4.3 4-Tier Triage Mapping & Phraseology Transformation Bank

Map every Tier 2/3 substantive summary item cleanly from `calibrated-scientific-defense` 4-Tier Triage:
- **Tier 1 (Verified Error/Overclaim)**: State the factual/analytical fix and report whether the main pattern holds or give the updated value: zero apologies.
- **Tier 2 (Legitimate Boundary/Clarity Gap)**: State affirmatively how the experimental unit, model structure, sensitivity check, or applicability boundary is defined, noting relocation of bulky diagnostics to Methods or SI.
- **Tier 3 (Misreading / Out-of-Scope Demand)**: Never scold. Frame positively as clarified presentation in Mode A; summarize any declined out-of-scope request in 1–2 neutral sentences inside Mode B's optional Editor-Only note.
- **Tier 4 (Irreducible Field-Wide Limit)**: Never apologize in the cover letter; note concisely that baseline constraints are stated once in Discussion Limitations.

| Move | Defective / Legacy Wording (Avoid) | Calibrated V1.0 Wording |
|---|---|---|
| **Opening gratitude** | `Thank you very much for your encouraging comments, which have greatly improved our manuscript.` | `Thank you for your careful and constructive evaluation of our manuscript.` |
| **Revision opener** | `We sincerely apologize for all oversights and have revised the paper accordingly.` | `We have revised the manuscript to address every comment raised during review, with coordinated updates across the text, figures, and supplementary material.` |
| **Verified language edit** *(ONLY if real)* | `We invited a native English speaker from [vendor], to polish our usage.` | `The revised text has also been edited for English clarity and consistency by [Verified Service or Colleague].` *(Omit if not performed.)* |
| **Deliverables inventory** | `... 6) point-to-point responses to reviewer's comments (attached below).` *(when uploaded separately)* | `... 6) point-by-point response to the reviewers' comments (submitted as a separate file).` |
| **Editor-only pushback** *(Mode B only)* | `We regret that funding and time constraints prevented running the 5-year warming trial requested by Reviewer 2.` | `One comment requested a multi-year warming manipulation; because this study evaluates ambient observations across established elevation plots, we retained the original study scope and stated this boundary explicitly in the Discussion.` |
| **Closing appeal** | `Thank you for considering this paper, which we revised to be timely and exciting for *Journal*.` | `We hope that these revisions address the evaluation concerns and respectfully request reconsideration for publication in *Target Journal Name*.` |

### 4.4 Prose Hygiene & Zero Internal Code Ban (`HYG-01`–`HYG-04`)

- Zero contractions (`don't`, `we've`, `it's`).
- Zero underscore identifiers (`plot_id`, `soc_stock_g_kg`): write physical terms (`plot identity`, `soil organic carbon stock`).
- Zero internal labels (`Option B`, `Model 1`, `Package B`, `Scenario A`, `gate_v06`, `R1_M2`, `v02`): replace with descriptive scientific nouns (`the mixed-effects model`, `the combined residue treatment`, `the baseline projection`).
- Zero em dashes (`—`), double hyphens (`--`), concept quotes around ordinary terms, CJK/full-width punctuation, or local filesystem paths. Use real en dashes (`–`) for line, year, and depth ranges (`Lines 118–124`, `0–30 cm`).

---

## 5. Privacy-Sanitized Synthetic Worked Examples (All 5 Archetypes)

*Every manuscript ID, title, journal name, author, institution, city, address, email, and quantitative scenario below is 100% synthetic.*

### Example 1: Tier 1: Concise Minor / Clean Revision (`151` words, Mode A or Mode B, Strictly 1 Page)

> **JABC-D-26-04182: Seasonal partitioning of dissolved nitrogen export across managed coastal watersheds**
>
> Dear Editor and Reviewers,
>
> Thank you for your constructive evaluation of our manuscript. We have revised the manuscript to address every comment raised during review and synchronized all affected text, figures, units, and supplementary tables accordingly.
>
> Here, we enclose six files documenting the revision: 1) highlights; 2) graphical abstract; 3) revised manuscript (clean copy); 4) revised manuscript with tracked changes; 5) updated high-resolution figure files and supplementary tables; and 6) point-by-point response to the reviewers' comments (submitted as a separate file).
>
> All authors have reviewed and approved the revised manuscript, and our authorship, funding, data availability, and conflict-of-interest declarations remain unchanged. Thank you for reconsidering this manuscript for publication in *Journal of Applied Biogeochemistry*.
>
> Yours sincerely,  
> **Wei Chen**  
> On behalf of all authors  
> Department of Environmental Earth Sciences, Coastal Polytechnic University  
> 18 Harbor Avenue, Harborview, HV 26600, Canada  
> E-mail: w.chen@coastal-poly.example

*(Switch salutation to `Dear Editor,` or `Dear Dr. [Surname],` whenever the portal restricts the cover letter to editors only.)*

### Example 2: Tier 2: Substantive Major Revision (`332` words, Mode B Editor-Only Default, 1 Page)

> **Re: Revision of Manuscript ESR-D-26-07319**  
> **Interactive controls of warming and soil moisture on alpine grassland soil respiration across elevation gradients**
>
> Dear Editor,
>
> Thank you for your careful and constructive evaluation. We submit the revised manuscript to *Environmental Systems Research* together with a complete point-by-point response. Every comment raised during review has been addressed, with coordinated updates across the manuscript, figures, and supplementary material.
>
> The revision introduces four substantive updates:
>
> 1. **Conceptual framing and inference scope.** We tightened the study framing so that observed respiration shifts are interpreted strictly as field-level responses to combined seasonal temperature and moisture variation, rather than attributing changes to an isolated microbial pathway.
>
> 2. **Experimental unit and statistical modeling.** We clarified that the field plot serves as the experimental unit. Seasonal endpoint comparisons use plot-level mixed-effects models, and repeated measurements include categorical sampling dates with plot-specific random intercepts.
>
> 3. **Primary metrics and sensitivity accounting.** Growing-season cumulative carbon efflux remains the primary response metric, while gap-filled annual estimates are retained as supplementary sensitivity checks (Tables S2 and S3). Conclusions are bounded explicitly to the three-year monitoring period.
>
> 4. **Geographic boundaries and auxiliary claims.** Interpretation is restricted to the three sampled alpine catchments without extrapolating across unmeasured permafrost zones. Unmeasured microbial explanations are framed strictly as bounded literature context, and unsupported auxiliary inferences were removed.
>
> One comment requested a multi-year reciprocal soil transplant; because this study evaluates ambient microclimate responses across established elevation plots, we retained the original study scope and stated this boundary explicitly in the Discussion.
>
> We have uploaded the clean revised manuscript, the revised manuscript with tracked changes, standalone point-by-point response letters, and updated figures and supplementary tables. All authors have approved the revision, and authorship and conflict-of-interest declarations remain unchanged. We respectfully request reconsideration for publication in *Environmental Systems Research*.
>
> Yours sincerely,  
> **Lin Zhao and Ming Sun**  
> On behalf of all authors  
> School of Ecological Sciences, Western Highland University, Highland City 73000, Switzerland  
> Center for Mountain Biogeochemistry, Alpine Research Institute, Clearview 81008, Switzerland  
> E-mail: l.zhao@whu.example; m.sun@ari.example

*(Mode A Adaptation: If the portal shares the cover letter with reviewers, switch salutation to `Dear Editor and Reviewers,` and delete the single editor-only paragraph beginning `One comment requested...`.)*

### Example 3A: Tier 3A: Resubmission After Rejection to Same Journal (`293` words, Mode B Editor-Only, 1 Page)

> **Re: Resubmission of Revised Manuscript (Formerly ESL-D-25-09214)**  
> **Soil organic carbon stability across soil depths under long-term residue return in temperate croplands**
>
> 14 October 2026
>
> Dear Dr. Sorensen,
>
> Thank you for your prior evaluation of manuscript ESL-D-25-09214 (decision dated 18 May 2026) and for the opportunity to submit a substantially revised version for fresh consideration in *Ecological Synthesis Letters*. We have rebuilt the analytical design and manuscript structure to resolve every core concern identified in the previous review round.
>
> Three decisive changes distinguish this resubmission from the earlier version:
>
> 1. **Expanded subsoil validation dataset.** We added 42 independent long-term field trials reporting 30–100 cm bulk density and carbon fractions (totaling 118 sites), resolving the earlier concern regarding sparse deep-soil coverage and enabling cross-validation by soil depth.
>
> 2. **Equivalent soil mass recalculation.** All stock comparisons were recomputed on an equivalent soil mass basis alongside fixed-depth inventories (Table 2; Supplementary Table S4). The positive carbon accrual response in the 0–30 cm layer remains consistent, whereas subsoil changes narrow to a statistically non-significant range and are now reported accordingly.
>
> 3. **Recalibrated mechanistic and regional scope.** Statements attributing stability gains to mineral-associated organic carbon turnover were replaced with directly measured particulate versus mineral-associated fraction ratios, and spatial summaries are bounded strictly to sampled temperate silt-loam croplands.
>
> Enclosed with this resubmission are the clean revised manuscript, a tracked comparison against the prior version, a complete point-by-point response addressing every comment from the earlier evaluation, and synchronized figures and supplementary files. This manuscript represents original work not under consideration elsewhere, all authors approve the resubmission, and no conflicts of interest exist. We respectfully request reconsideration for publication in *Ecological Synthesis Letters*.
>
> Yours sincerely,  
> **Haiyan Wu**  
> On behalf of all authors  
> College of Soil and Water Resources, Northern Agricultural Institute, Meadowbrook 11086, Canada  
> E-mail: h.wu@northern-agri.example

### Example 3B: Tier 3B: Journal Transfer / Cascade Cover Letter (`284` words, Mode B Editor-Only, 1 Page)

> **Re: Transfer Submission to Regional Ecosystem Dynamics (Prior Manuscript JGBP-25-11408)**  
> **Hydrological connectivity is closely associated with seasonal methane fluxes across managed floodplain wetlands**
>
> 14 October 2026
>
> Dear Editor,
>
> We submit our revised manuscript for consideration as a Research Article in *Regional Ecosystem Dynamics* following an editorial transfer offer from *Journal of Global Biogeochemical Processes* (prior manuscript JGBP-25-11408). While the earlier evaluation noted that our catchment-scale hydrological analysis was more specialized than the global scope of the initial journal, its focus on watershed-level water-table dynamics and wetland management aligns directly with the regional ecosystem readership of *Regional Ecosystem Dynamics*.
>
> Before completing this transfer, we revised the manuscript thoroughly in response to the prior peer-review reports:
>
> 1. **Water-table variable separation.** We separated groundwater recharge from surface inundation duration using continuous piezometer records across all 16 monitoring stations (Methods Section 2.3; Fig. 3), clarifying how inundation timing corresponds to peak summer emissions.
>
> 2. **Uncertainty propagation across flux chambers.** Bootstrapped chamber-to-catchment scaling intervals were added to Table 1 and Fig. 4, replacing earlier single-value regional totals and narrowing basin-wide extrapolations.
>
> 3. **Streamlined management relevance.** Introductory and discussion sections were reorganized around practical levee-gate scheduling thresholds relevant to regional wetland restoration managers, while secondary calibration diagnostics were moved to Supplementary Tables S1–S3.
>
> We enclose the clean revised manuscript, updated figures and supplementary files, and our complete point-by-point response to the prior peer-review comments alongside the original review reports. The work is original, is not under review at any other journal, and has been approved by all authors with no competing interests. We respectfully submit this manuscript for consideration in *Regional Ecosystem Dynamics*.
>
> Yours sincerely,  
> **Jianfeng Li**  
> On behalf of all authors  
> Institute of Catchment Hydrology, Central River University, Riverford 43007, Netherlands  
> E-mail: j.li@central-river.example

### Example 3C: Tier 3C: Formal Editorial Appeal (`325` words, Mode B Editor-Only, 1–1.5 Pages)

> **Re: Request for Editorial Reconsideration of Manuscript JABC-D-26-03811**  
> **Controls of canopy interception on throughfall nitrate flux in subtropical plantation stands**
>
> 14 October 2026
>
> Dear Dr. Sorensen,
>
> We respectfully request editorial reconsideration of the rejection decision dated 28 September 2026 for manuscript JABC-D-26-03811 in *Journal of Applied Biogeochemistry*. We fully respect editorial discretion regarding journal priorities, and we submit this appeal solely because the decision rested on two verifiable methodological misunderstandings that are directly resolved by data already included in the manuscript.
>
> 1. **Plot replication and pseudoreplication assessment.** The decision summary noted that throughfall collectors were treated as independent replicates within a single stand. In fact, all treatment contrasts were analyzed using stand-level means across four spatially independent replicate stands per species (n = 12 stands total; Methods Section 2.2, Lines 118–124; Table 1), with individual collectors nested strictly as subsamples to quantify within-stand variance.
>
> 2. **Dry-deposition blank correction.** The primary technical critique questioned whether bulk rainfall collectors confounded canopy leaching with dry deposition. As documented in Methods Section 2.4 (Lines 162–171) and Supplementary Table S2, paired wet-only collectors and inert surrogate foliage blanks were operated continuously during every storm event, constraining dry-deposition contributions to 14–19% of net throughfall nitrate flux.
>
> We recognize that both methodological safeguards can be made immediately visible where the sampling design is first introduced. If you grant an opportunity to submit a revised version, we are prepared to (a) move the nested replication diagram from Supplementary Fig. S1 into main Fig. 1, (b) present the dry-deposition mass balance directly in Results Section 3.1, and (c) address every remaining minor comment in a full point-by-point response.
>
> Thank you for your time and fair consideration of these factual clarifications. We remain fully respectful of your final decision and are ready to upload the revised files upon invitation.
>
> Yours sincerely,  
> **Wei Chen**  
> On behalf of all authors  
> Department of Environmental Earth Sciences, Coastal Polytechnic University  
> 18 Harbor Avenue, Harborview, HV 26600, Canada  
> E-mail: w.chen@coastal-poly.example

---

## 6. Pre-Delivery Dual-Gate QA Checklist

Every generated Revision Cover Letter (`.md` draft and final `.docx`) MUST pass **both** automated gates plus visual render verification with `FAIL == 0`:

### Gate 1: Automated OOXML, Structure & Hygiene Audit (`audit_correspondence.py --mode revision_cover_letter`)
1. **Page Geometry (`PAGE-01`, `PAGE-02`)**: Portrait A4 (`11906 × 16838 dxa`), margins `72 / 72 / 90 / 90 pt` (`1440 / 1800 dxa`).
2. **Font & Monochrome Purity (`FONT-01`, `FONT-02`, `SIZE-01`, `COLOR-01`)**: `100%` `Times New Roman`, `100%` `12.0 pt` (`sz="24"`), `#000000` only; *Journal Name* italicized on every occurrence.
3. **Zero Legacy Artifacts (`XML-01`–`XML-03`, `HL-01`, `SHD-01`, `BLANK-01`, `BLANK-02`)**: Valid XML, `0` `#EFEFEF` shading nodes, `0` highlights, `0` comments, `0` tracked changes, `0` empty spacer paragraphs, `0` trailing spaces, `0` paragraphs with `first_line_pt > 0`.
4. **Alignment & Hanging Indents**: `jc="left"` on banner, date, salutation, closing, and signature lines; `jc="both"` on body prose, numbered items (`left=18 pt / hang=18 pt`), and file manifest.
5. **Mandatory Structure & Package Parity (`STRUCT-01`)**: Verified Manuscript ID, salutation, revision confirmation, sign-off + email, exact 1-to-1 match between listed deliverables and actual uploaded files, and zero phantom `(attached below)` pointers.
6. **Word & Render Budget (`BUDGET-01`)**:
   - Tier 1: `150–220` words (`120–250` clean pass) AND rendered PDF `page_count == 1`.
   - Tier 2: `260–380` words (`220–450` clean pass) AND rendered PDF `page_count == 1` (`<= 2` only if justified with `>= 4` body lines above an intact signature block).
   - Tier 3: `280–450` words (`<= 2` rendered pages, intact signature block).
7. **Micro-Typography & Leakage (`HYG-01`–`HYG-04`, `PRIV-01`)**: Zero contractions, zero `point-to-point`, zero `Tel:` missing space, zero internal codes or underscore strings, zero `[VERIFY:]` placeholders, zero em dashes, zero CJK/full-width characters, zero local paths.

### Optional Companion Check: Sibling Stance Auditor (`calibrated-scientific-defense/scripts/defense_stance_audit.py`)
- When sibling skill `calibrated-scientific-defense` is installed, you may optionally run its companion stance check alongside Gate 1 (`audit_correspondence.py` already enforces apology, flattery, pushback, code-hygiene, and blindness checks standalone):
  - **Mode A (`joint_editor_and_reviewers`)**: `python <calibrated-scientific-defense>/scripts/defense_stance_audit.py --mode response <file.docx>` -> verify zero cross-reviewer leaks.
  - **Mode B (`editor_only`)**: `python <calibrated-scientific-defense>/scripts/defense_stance_audit.py --mode response <file.docx> --allow-cross-reviewer`.
