# Initial Submission Cover Letter Operational Manual (`bopeng-coverletter-and-response` V1.0)

> **Mode**: `--mode initial_cover_letter`  
> **Typography & OOXML Authority**: See [`typography_and_layout_spec.md`](typography_and_layout_spec.md) for every exact twip, half-point, alignment, and package-hygiene rule.  
> **Core Mission**: Produce a crisp, evidence-grounded, strictly 1-page initial submission cover letter (`320–430` words) that enables immediate editorial triage without hype, flattery, fabricated claims, or template artifacts.

---

## 1. Operational Layout Snapshot & Strict 1-Page Fit Protocol

### 1.1 Locked Format Summary (Synced with `typography_and_layout_spec.md`)

- **Page Setup**: A4 Portrait (`595.3 × 841.9 pt`, `11906 × 16838 dxa`), Top/Bottom margins `72.0 pt` (`2.54 cm`, `1440 dxa`), Left/Right margins `90.0 pt` (`3.175 cm`, `1800 dxa`), Header/Footer `36.0 pt` (`1.27 cm`, `720 dxa`), both empty. Use `--paper letter` (`12240 × 15840 dxa`) for US-domiciled journals (e.g., AGU, ESA, AAAS) or `--paper letter_compact` (`65.2 pt` / `1304 dxa` T/B) when a ~420-word letter needs extra vertical room on US Letter.
- **Typography**: `100%` `Times New Roman` (`11.0 pt`, `w:sz="22"`) set on `docDefaults`, `Normal`, and every run. Strict monochrome `#000000`; zero color accents, zero highlights (`w:highlight`), zero paragraph shading (`w:shd`), zero tables, zero embedded images, zero Word comments, zero tracked changes.
- **Spacing & Geometry**: Zero empty spacer `<w:p/>` paragraphs; body prose uses `1.15×` (`276`) line spacing and `after = 6.0 pt` (`120 dxa`); compact metadata stacks (Recipient Header, Signature) use `1.10×` (`264`) line spacing and `after = 1.0 pt` (`20 dxa`) internally; universal `0.0 pt` indentation (`first/left/hanging = 0`). Justified (`both`) strictly on multi-line prose paragraphs (Parts 3, 4A–4C, 5, and Closing sentence); left-aligned (`left`) on Date, Recipient Header, Salutation, optional Part 4D referee list, Sign-off (`Sincerely,`), and Signature stack.
- **Inline Emphasis**: *Italics* strictly for *Journal Names*, scientific binomials, and mathematical/statistical symbols (*p*, *R*). **Bold** restricted to the corresponding author's name in the signature stack; manuscript title in Part 3 uses double quotation marks in roman (non-bold) text.

### 1.2 Strict 1-Page Fit & Overflow Compression Ladder

Every initial submission cover letter MUST fit cleanly on **1 single rendered page** (verified by exporting `.docx` to PDF/PNG via LibreOffice or Microsoft Word and asserting `page_count == 1` with balanced bottom whitespace). If a draft spills onto Page 2, apply fixes strictly in this order: never shrinking text below `10.5 pt` or margins below `2.00 cm` (`56.7 pt`):

1. **Prose Tightening First (Preferred)**: Cut redundant scope sentences, merge overlapping clauses in Part 4, or tighten total length into the `340–390` word sweet spot.
2. **Spacing Tuning Second**: Reduce body `after` spacing from `6.0 pt` (`120 dxa`) to `4.5 pt` (`90 dxa`), transition breaks (`recipient_last_line`) from `8.0 pt` (`160 dxa`) to `6.0 pt` (`120 dxa`), and body `line` spacing from `1.15×` (`276`) to `1.08×` (`260`).
3. **Margin Adjustment Third**: For US Letter, switch to `--paper letter_compact` (`65.2 pt` T/B); on A4, narrow Left/Right from `90.0 pt` (`3.175 cm`) to `72.0 pt` (`2.54 cm`, still cleanly inside `PAGE-02`'s zero-warning band `69–93 pt`).
4. **Font Size Last Resort Only**: Reduce uniform font size from `11.0 pt` (`22`) to `10.5 pt` (`21`) ONLY when unavoidable multi-line affiliations or journal-mandated referee/related-manuscript disclosures push a tight `<= 420`-word letter onto Page 2. Never mix font sizes within body prose.

---

## 2. Canonical 6-Part Rhetorical Architecture & Craft Rules

Every initial submission cover letter follows a fixed **6-part architecture** (plus one conditional slot inside Part 4). Parts 1 through 6 are mandatory; omitting the header, co-author approval, or verifiable quantitative results fails audit.

### Part 1: Date & Recipient / Journal Header Block (`8–22` words, 3–4 short lines, left-aligned)
- **Date Line**: Use an unambiguous full-month format: `14 October 2026` (UK/international journals) or `October 14, 2026` (US journals). Never use numeric ambiguous dates (`10/14/2026`).
- **Recipient Stack**:
  - *Verified Chief or Handling Editor*:
    - `Prof. [First Name] [Last Name]` (or `Dr. [First Name] [Last Name]`)
    - `[Exact Editorial Role, e.g., Editor-in-Chief]`
    - `*Target Journal Name*` (italicized)
  - *Unassigned or Team-Edited Board (e.g., Nature Portfolio)*:
    - `Editorial Office` (or `The Editors`)
    - `*Target Journal Name*` (italicized)
- **Craft Rule**: Verify the current Editor-in-Chief before naming anyone. Never paste outdated editor names from older templates or ship bracket placeholders.

### Part 2: Salutation (`2–4` words, 1 line, left-aligned)
- **Verified Named Editor**: `Dear Prof. [Surname],` or `Dear Dr. [Surname],`
- **Single-Editor Disciplinary Journal (Editor Unknown)**: `Dear Editor,`
- **Team-Edited / Nature Portfolio Journal**: `Dear Editors,`
- **Punctuation Rule**: Standardize on a **comma** (`,`) rather than an abrupt business colon (`Dear Editor:`).

### Part 3: Opening Submission Statement (`25–45` words, 1 paragraph, 1–2 sentences, justified)
- **Editorial Function**: Immediate triage: identifies *what* is submitted, *exact article category*, *exact manuscript title*, *author team*, and *target journal (plus section or special issue, if any)*.
- **Mandatory Craft Checklist**:
  1. Match the journal's official article category menu verbatim (`Research Article`, `Original Research Article`, `Article`, `Letter`, `Short Communication`).
  2. Quote the exact manuscript title in double quotation marks (`"..."`), roman (non-bold), verified character-for-character against the manuscript title page (capitalization, hyphens vs. en dashes, subscripts/superscripts, and clean end punctuation).
  3. Italicize `*Target Journal Name*` consistently on every occurrence.
  4. **Co-Author Attribution Rule**:
     - `1` author: omit the co-author sentence.
     - `2–6` authors: name every co-author cleanly with commas and `and` before the final name (`The manuscript is co-authored by A, B, and C.`).
     - `>= 7` authors: write `I am submitting this manuscript on behalf of all co-authors.` or `by [First Author] et al.` to protect the 1-page budget.
  5. Mention a special issue or named subject section only if actually submitting to one.

### Part 4: Scientific Value & Specific Journal Fit (`190–265` words, 2–3 tight paragraphs, justified)
Never recycle the abstract verbatim, and never write an empty 150-word paragraph praising the journal without concrete data. Choose either the default 3-paragraph architecture or the compact 2-paragraph variant:

- **Default 3-Paragraph Structure (`190–265` words)**:
  - **Paragraph 4A: Problem, Specific Knowledge Limit & Study Design (`65–90` words)**:
    - *Sentence 1*: Name the concrete scientific problem and state precisely what prior studies could not resolve or assumed without testing (ban `fills a critical gap`).
    - *Sentences 2–3*: State exactly what this study did: observational, experimental, or modeling design, geographic/temporal/sample scale, and primary analytical method.
  - **Paragraph 4B: Key Quantitative Findings & Bounded Advance (`75–100` words)**:
    - *Sentences 1–2*: Deliver **1–3 verified, unit-bearing quantitative results** with uncertainty (`±` or 95% confidence interval), sample size, or comparison baseline directly from the manuscript.
    - *Sentence 3*: State plainly what these results change in scientific understanding, model parameterization, or environmental management: strictly bounded by the actual study design (no causal overclaiming from observational correlations).
  - **Paragraph 4C: Specific Significance & Target Journal Fit (`45–75` words)**:
    - *Sentences 1–2*: Connect the study's concrete outputs to **specific themes, methods, or decision questions published in *Target Journal Name***, naming the exact reader sub-communities who will use these findings. Zero journal flattery; zero `adheres to the aims and scope` boilerplate.
- **Compact 2-Paragraph Variant (`180–235` words; ideal for Letters, Short Communications, or AGU GRL)**:
  - **Paragraph 4A (`115–145` words)**: Problem + Specific Limitation + Study Design + Key Quantitative Findings.
  - **Paragraph 4B (`65–90` words)**: Core Bounded Advance + Specific Journal Fit.
- **Conditional Part 4D: Referees, Related Manuscripts, or Pre-Submission Context (`0–50` words; OMIT BY DEFAULT)**:
  - Include **only** when the journal explicitly requests cover-letter referee lists or transparency disclosures:
    - *Suggested / Excluded Referees*: Maximum `2–3` names, each with institutional affiliation, verified institutional email, and a 1-clause objective domain rationale (or neutral conflict statement for exclusions). If the submission portal collects referees in separate form fields, **omit completely**.
    - *Pre-Submission Inquiry / Related Manuscripts*: 1–2 factual sentences citing the editorial inquiry ID or disclosing closely related manuscripts under review or in press elsewhere.

### Part 5: Mandatory Journal Declarations Block (`45–85` words, 1 compact paragraph, justified)
Assemble every applicable legal and ethical assurance accurately without false blanket claims:

| Declaration Element | Required Status | Exact Truth-Preserving Wording |
|---|---|---|
| **1. Originality & Exclusivity (No Preprint)** | Mandatory (if no preprint/prior abstract) | `This manuscript is original, has not been published elsewhere, and is not under consideration by another journal.` |
| **1b. Originality & Exclusivity (Preprint / Conference Abstract Exists)** | Mandatory guardrail (replaces 1 whenever a preprint exists) | `This manuscript has not been published in a peer-reviewed journal and is not under consideration elsewhere. An earlier version was posted as a preprint on [Server Name] ([DOI/URL]) [and/or presented in abstract form at Conference Name, Year].` *(NEVER claim "not presented elsewhere in part" when a preprint exists.)* |
| **2. Co-Author Approval** | Mandatory | `All authors have reviewed and approved the final version of the manuscript and agree to its submission to *Target Journal Name*.` |
| **3. Competing Interests** | Mandatory | *None*: `The authors declare no competing financial or non-financial interests.` · *Separate form*: `Competing interests are declared in the separate disclosure form accompanying this submission.` · *Present*: One factual sentence matching the manuscript disclosure. |
| **4. Data & Code Availability** | Recommended (mandatory for AGU, Nature Portfolio, open-data journals) | `All datasets and analysis scripts supporting the findings are archived [or available for peer review] as detailed in the Data Availability statement.` |
| **5. Related Manuscripts Disclosure** | Mandatory for Nature Portfolio; conditional elsewhere | `No related manuscripts from our group are currently under consideration or in press at any other journal.` *(Or list each related manuscript factually.)* |
| **6. Ethics / Field Permits** | Conditional (when applicable) | `Field sampling [or human/animal research] complied with institutional and national regulations under permit/protocol [ID].` |
| **7. Generative AI Disclosure** | Conditional (only if journal mandates cover-letter disclosure) | One concise factual sentence matching the publisher's policy and manuscript Methods/Acknowledgments. |

### Part 6: Closing & Corresponding Author Signature Block (`30–60` words)
- **Closing Sentence (`10–18` words, justified)**: `Thank you for considering our manuscript for publication in *Target Journal Name*. We look forward to your editorial decision.` (or concise `Thank you for your consideration. We look forward to your response.`).
- **Sign-Off (`left`)**: `Sincerely,` (or `Yours sincerely,`).
- **Corresponding Author Contact Stack (`left`, tight `1.0 pt` internal spacing)**:
  - `**[Full Name]**, [Optional Degree/Title, e.g., Ph.D. or Prof.] (Corresponding author)`
  - `[Department or Institute], [University or Organization]`
  - `[Street Address], [City] [Postal Code], [Country]` *(consistent postal format; add a second affiliation line only when formally required)*
  - `E-mail: [institutional.email@domain.edu]` *(always one space after the colon; plain `#000000` text, no blue hyperlink)*
  - `Tel: [+CC-Area-Number]` *(optional; verify area code matches current institution)*
  - `ORCID: [0000-0000-0000-0000]` *(optional)*
  - **Fax Rule**: Omit `Fax:` by default unless the user explicitly provides an active fax number.

---

## 3. Granular Word Budget & Publisher Adaptation Matrix

### 3.1 Exact Word & Paragraph Budget

| Structural Part | Paragraphs / Lines | Prose Sentences | Word Budget | Hard Guardrail |
|---|---|---|---|---|
| **Part 1: Date & Recipient Header** | 3–4 lines |: | `8–22` | Verified editor or generic office; exact italicized journal name |
| **Part 2: Salutation** | 1 line |: | `2–4` | Comma punctuation (`,`); zero placeholder brackets |
| **Part 3: Opening Statement** | 1 | 1–2 | `25–45` | Official category + verbatim quoted title + italicized journal |
| **Part 4: Scientific Value & Fit** | 2–3 | 7–11 | `190–265` | `>= 1` unit-bearing quantitative result; concrete journal fit |
| *(Conditional Part 4D: Referees / Related)* | *(0–1)* | *(1–3)* | *(0–50)* | *Include only if required; must still fit 1 rendered page* |
| **Part 5: Declarations** | 1 | 3–5 | `45–85` | Originality, exclusivity, co-author approval, competing interests (+ preprint/data/related work if applicable) |
| **Part 6: Closing & Signature** | 1 + 4–6 lines | 1–2 | `30–60` | Complete contact details; plain black text; zero stray highlights |
| **Total Letter** | **12–18 non-empty** | **12–18** | **Target: `320–430` words** *(Sweet spot: `350–400`)* | **Audit Clean Pass: `250–460w` · Warn: `180–249` / `461–550` · Hard Fail: `< 180` / `> 550` · Render: Strictly 1 Page** |

### 3.2 Publisher & Journal-Tier Adaptation Table

| Feature | Elsevier | Wiley | Springer (Non-Nature) | AGU | Nature Portfolio |
|---|---|---|---|---|---|
| **Representative Venues** | *Global Environmental Change*, *Forest Ecology and Management*, *Science of the Total Environment* | *Global Change Biology*, *Ecology Letters*, *Earth's Future* | *Biogeochemistry*, *Plant and Soil*, *Climatic Change* | *Global Biogeochemical Cycles*, *JGR*, *Geophysical Research Letters* | *Nature*, *Nature Geoscience*, *Nature Climate Change*, *Nature Communications* |
| **Default Paper Size** | A4 (`--paper a4`) | A4 (Letter accepted) | A4 (`--paper a4`) | US Letter (`--paper letter`; A4 accepted) | A4 (`--paper a4`) |
| **Target Word Count** | `330–420` words | `320–400` words | `330–420` words | `300–380` words (`<= 350` for *GRL*) | `350–430` words |
| **Default Salutation** | `Dear Editor,` or `Dear Prof. [Name],` | `Dear Prof. [Name],` or `Dear Editor,` | `Dear Editor,` or `Dear Prof. [Name],` | `Dear Editor,` or `Dear Prof. [Name],` | `Dear Editors,` (or named editor from prior inquiry) |
| **Scientific Framing Emphasis** | Clear problem, dataset/method rigor, headline numbers, explicit match to journal scope and applied environmental relevance. | Broad disciplinary advance beyond a local case study; concise theoretical + empirical takeaway; data openness. | Direct methodological clarity, verified results, clear fit to journal subject track. | Crisp physical or biogeochemical finding with exact units/scales; immediate Earth-science utility; FAIR data compliance. | **Cross-disciplinary conceptual advance**: lead with *why the finding shifts understanding across fields*, not merely a regional inventory; explicitly contrast against prior assumptions. |
| **Referees in Cover Letter** | Omit (collected in Editorial Manager) unless journal guide requests. | Omit (collected in Research Exchange / ScholarOne) unless requested. | Omit (collected in SNAPP / Editorial Manager). | Omit (collected in GEMS). | **Permitted & common**: concise suggested/excluded referee requests with neutral rationale allowed when needed. |
| **Special Declarations** | Originality, exclusivity, co-author approval, competing interests; ensure title/highlights match portal. | Originality, exclusivity, co-author approval, competing interests, ethics and data availability. | Originality, exclusivity, co-author approval, competing interests, funding/ethics consistency. | Exclusivity, co-author approval, competing interests, **explicit FAIR open-data/code repository readiness**. | Exclusivity, co-author approval, competing interests, **mandatory related-manuscripts disclosure**, **preprint server + DOI**, and any prior inquiry ID. |

---

## 4. Zero-Fabrication Gate, Anti-AI Cliché Ban & Defect Repair

### 4.1 Strict Evidence-Grounding & Zero-Fabrication Rules

1. **Source Traceability**: Every number, unit, uncertainty (`±` or 95% CI), sample size, temporal window, and geographic scope in Part 4 MUST trace directly to the user's manuscript, abstract, or structured brief.
2. **Metadata Halt Rule**: If the user has not supplied the target journal name, official article category, co-author list, submission date, preprint status, competing-interest status, or corresponding-author contact details, **stop and request the missing fields** (or output a separate plain-text missing-fields checklist) instead of inventing details or shipping `[INSERT ...]` brackets inside a final `.docx`.
3. **Title & Author Exact Parity**: Verify the quoted title in Part 3 character-for-character against the manuscript title page.
4. **Numeric & Unit Precision**: Attach units to all physical quantities (`318 ± 46 g C m⁻² yr⁻¹`), insert thousands separators in 5+ digit counts (`14,250` rather than `14250`), use en dashes (`–`) for numeric/year/depth ranges (`0–30 cm`, `2005–2024`), and spell out abbreviations at first use (never define an abbreviation used only once).

### 4.2 Banned AI Hype, Flattery, Overclaiming & Hygiene Clichés

Enforce zero tolerance (`0` hits) across the entire letter:

| Violation Category | Banned Expressions / Patterns | Plain-English Replacement Rule |
|---|---|---|
| **Journal Flattery & Empty Scope Fit** | `prestigious journal`, `esteemed journal`, `renowned journal`, `top-tier journal`, `high-impact journal`, `publishes high-quality research`, `adheres to the aims and scope`, `strongly aligned with the aims and scope`, `timely and exciting` | Name the concrete topics, analytical problems, and reader communities the journal serves and show specifically how this manuscript contributes. |
| **Hype & Unverified Priority** | `groundbreaking`, `revolutionary`, `seminal`, `unprecedented`, `game-changing`, `transformative`, `novel paradigm`, `paradigm shift`, `fills a critical gap` / `major knowledge gap`, `landmark`, `breakthrough`, unverified `first-ever` / `for the first time` | State the concrete empirical limitation of prior studies and report the bounded advance. Use `first` only if strictly scoped and verified in the manuscript. |
| **AI Inflated Verbs & Abstract Filler** | `utilize`, `elucidate`, `illuminate`, `unravel`, `decipher`, `underscore`, `showcase`, `corroborate`, `foster`, `bolster`, `orchestrate`, `delve`, `tapestry`, `synergy`, `linchpin`, `cornerstone`, `plethora`, `myriad`, `crucially`, `intriguingly`, `remarkably`, `profoundly`, `pivotal`, `paramount`, `holistic`, `multifaceted`, `nuanced`, `whereby`, `inasmuch as`, `whilst`, `serves to` | Use direct verbs and concrete nouns: `use`, `explain`, `show`, `support`, `strengthen`, `examine`, `measure`, `estimate`, `compare`, `where`, `because`, `while`. |
| **Causal Overclaiming & Stacked Hedges** | `proves`, `conclusively demonstrates`, `drives`, `governs`, `controls` (when the study uses observational correlation or spatial regression); stacked hedges (`may potentially`, `might possibly`, `could perhaps`) | Match inference verbs to the actual study design (`is associated with`, `explains 58% of cross-site variance`, `predicts`, `sensitivity tests indicate`); use at most one plain hedge per sentence. |
| **Informal Register & Hygiene Leaks** | Contractions (`don't`, `we've`, `it's`), internal codes (`P001`, `M1`, `v02`, `OptionB`), underscore variable strings (`soil_carbon`, `study_site`, `_____`), unresolved placeholders (`[Insert]`, `TBD`, `XXXX`), em-dash clause insertions (`—`), slash-stacked synonyms (`insights/implications/guidance`), local paths | Formal full-word English, verified facts only, commas or parentheses instead of em dashes, zero underscores, zero placeholders, zero comments/highlights. |

### 4.3 Synthetic Before / After Defect-Repair Reference

| Recurring Flaw | Weak / Defective Wording (Synthetic) | Repaired Canonical Wording (Synthetic) |
|---|---|---|
| **Empty Scope Flattery** | *"We believe this paper fits your prestigious journal because it publishes high-quality work and aligns strongly with your aims and scope."* | *"These depth-resolved root turnover measurements directly serve readers working on soil-profile carbon parameterization and grassland drought responses."* |
| **Vague Value Without Numbers** | *"We utilized machine-learning models to elucidate carbon storage dynamics and provide valuable insights for management."* | *"Combining 640 root records with mixed-effects modeling, we find that 44% of annual root carbon input (140 ± 28 g C m⁻² yr⁻¹) occurs below 30 cm, cutting subsoil model bias by 31%."* |
| **False Blanket Exclusivity When Preprint Exists** | *"This manuscript has not been published or presented elsewhere in part or in entirety."* | *"This manuscript has not been published in a peer-reviewed journal and is not under consideration elsewhere. An earlier version was posted as a preprint on EarthArXiv (DOI)."* |
| **Missing Co-Author Approval & Sloppy Punctuation** | `Dear Editor:` · `titled "Study Title" The paper was coauthored by A, B, C.` · *(no co-author approval sentence)* | `Dear Prof. Lindholm,` · `titled "Study Title," for consideration... co-authored by A, B, and C.` · `All authors have reviewed and approved the final version...` |

---

## 5. Modular Blueprint & Privacy-Sanitized Synthetic Worked Examples

*All names, institutions, contact details, titles, datasets, and quantitative values below are 100% synthetic.*

### 5.1 Annotated Slot Blueprint (Aligned with `build_correspondence_docx.py --mode initial_cover_letter`)

```text
[Part 1: Date & Recipient Header: Left-aligned, 11.0 pt TNR]
{DD Month YYYY}

{Prof./Dr. Verified Editor Name}            (omit name/title if unknown; use "Editorial Office" or "The Editors")
{Editor-in-Chief}
*{Target Journal Name}*

[Part 2: Salutation: Left-aligned]
Dear {Prof. Surname / Editor / Editors},

[Part 3: Opening Submission Statement: Justified | 25–45 words]
We wish to submit our {Official Article Type}, titled "{Exact Manuscript Title}," for consideration for publication in *{Target Journal Name}*. The manuscript is co-authored by {Author List or "I am submitting this work on behalf of all co-authors"}.

[Part 4A: Problem, Knowledge Limit & Approach: Justified | 65–90 words]
{1 sentence stating the concrete scientific problem and what prior studies left unresolved.} {1–2 sentences describing study design, scale, and primary analytical method.}

[Part 4B: Key Quantitative Findings & Core Advance: Justified | 75–100 words]
{1–2 sentences reporting 1–3 unit-bearing quantitative results with uncertainty or comparison baseline.} {1 sentence stating what the findings change in understanding or estimation accuracy, strictly within evidence bounds.}

[Part 4C: Specific Journal Fit: Justified | 45–75 words]
{1–2 sentences linking the study's concrete outputs to specific topics and reader sub-communities of *Target Journal Name*.}

[Part 5: Mandatory Declarations: Justified | 45–85 words]
This manuscript is original, has not been published elsewhere, and is not under consideration by another journal. {Preprint sentence if applicable.} All authors have reviewed and approved the final manuscript and agree to its submission to *{Target Journal Name}*. The authors declare no competing financial or non-financial interests. {Optional data/code, related-manuscripts, or ethics sentence.}

[Part 6: Closing & Signature Block: Closing justified; Sign-off & Contact stack left-aligned]
Thank you for considering our manuscript for publication in *{Target Journal Name}*. We look forward to your editorial decision.

Sincerely,
**{Corresponding Author Full Name}**, {Degree/Title} (Corresponding author)
{Department or Institute}, {University or Organization}
{Street Address, City, Postal Code, Country}
E-mail: {institutional.email@domain.example}
Tel: {+CC-XXX-XXXX-XXXX}                    (optional)
```

### 5.2 Synthetic Worked Example A: Disciplinary Journal (Elsevier / Wiley / Springer / AGU Style)

*(Synthetic scenario: temperate grassland subsoil root-carbon turnover. Exact length: **353 words**; fits cleanly on 1 A4 or US Letter page at `11.0 pt` Times New Roman.)*

> 14 October 2026
>
> Prof. Henrik Lindholm  
> Editor-in-Chief  
> *Journal of Applied Ecosystem Biogeochemistry*
>
> Dear Prof. Lindholm,
>
> We wish to submit our Research Article, titled "Subsoil root turnover accounts for nearly half of annual organic carbon inputs in temperate grasslands," for consideration for publication in *Journal of Applied Ecosystem Biogeochemistry*. The manuscript is co-authored by Lin Wei, Marta Alvarez, and David Okafor.
>
> Earth system models commonly infer belowground carbon allocation in grasslands from topsoil measurements (0–30 cm) and apply fixed root-to-shoot ratios across climates. However, sparse direct observations below 30 cm leave total profile carbon inputs poorly constrained. Here, we compiled 640 minirhizotron and sequential-coring records from 42 temperate grassland sites spanning 2005–2024 and combined depth-specific turnover modeling with hierarchical mixed-effects regression to quantify fine-root production down to 100 cm.
>
> Across all sites, annual fine-root carbon input to 100 cm averaged 318 ± 46 g C m⁻² yr⁻¹, with 44% (140 ± 28 g C m⁻² yr⁻¹) occurring between 30 and 100 cm. Subsoil root turnover scaled more strongly with growing-season water deficit than with mean annual temperature, explaining 58% of cross-site variance in deep carbon input. Replacing fixed topsoil-extrapolated parameters with depth-specific turnover rates reduced model bias in subsoil organic carbon stocks by 31% across independent validation sites.
>
> These findings directly serve the readership of *Journal of Applied Ecosystem Biogeochemistry* interested in belowground carbon accounting, soil-profile parameterization, and grassland drought responses. By providing an open, profile-wide benchmark dataset alongside simple empirical equations, the study supports improved parameterization of land-surface models and regional carbon budgets.
>
> This manuscript is original, has not been published elsewhere, and is not under consideration by another journal. All authors have reviewed and approved the final version and agree to its submission to *Journal of Applied Ecosystem Biogeochemistry*. The authors declare no competing financial or non-financial interests. All compiled data and analysis scripts are archived as detailed in the Data Availability statement.
>
> Thank you for considering our manuscript for publication. We look forward to your editorial decision.
>
> Sincerely,  
> **Lin Wei**, Ph.D. (Corresponding author)  
> Department of Earth System Science, Horizon University  
> 120 Meridian Avenue, Northbridge, NB 40210, Canada  
> E-mail: l.wei@horizon-univ.example  
> Tel: +1-555-019-4821

### 5.3 Synthetic Worked Example B: Cross-Disciplinary Flagship Journal (Nature Portfolio Style)

*(Synthetic scenario: subalpine lake winter mixing and hypolimnetic oxygen loss, with preprint and related-manuscripts compliance. Exact length: **373 words**; fits cleanly on 1 A4 page at `11.0 pt` Times New Roman.)*

> 14 October 2026
>
> The Editors  
> *Nature Freshwater Dynamics*
>
> Dear Editors,
>
> We wish to submit our Article, titled "Shortened ice cover reorganizes winter mixing and bottom-water oxygen loss in subalpine lakes," for consideration for publication in *Nature Freshwater Dynamics*. I am submitting this work on behalf of all co-authors.
>
> Climate assessments of freshwater lakes have centered largely on summer stratification, assuming that winter ice retreat mainly shifts spring phytoplankton timing. Yet how declining winter ice duration alters full-water-column physical mixing and hypolimnetic oxygen budgets across mountain basins has remained unresolved because continuous under-ice sensor records are scarce. We synthesized 12 years of high-frequency thermistor and dissolved-oxygen profiles from 28 subalpine lakes alongside a one-dimensional hydrodynamic model forced by bias-corrected reanalysis data (1980–2024).
>
> We find that when seasonal ice duration falls below 55 days, inverse winter stratification breaks down intermittently during mid-winter wind events, increasing vertical heat exchange by 62 ± 14% relative to continuously ice-covered winters. This earlier mid-winter warming advances the onset of spring thermal stratification by 19 days (95% confidence interval: 14–24 days), extending the anoxic period in bottom waters by 27% during the following summer. Thus, winter ice loss couples directly to late-summer deoxygenation rather than acting as an isolated cold-season perturbation.
>
> Because seasonal ice retreat is accelerating across temperate and mountain regions worldwide, these cross-season physical–biogeochemical linkages are directly relevant to *Nature Freshwater Dynamics* readers across limnology, physical climatology, and freshwater conservation. The threshold behavior we document provides a transferable physical basis for forecasting hypoxia risk in drinking-water reservoirs and cold-water fisheries.
>
> This manuscript has not been published in a peer-reviewed journal and is not under consideration elsewhere. An earlier version was posted as a preprint on EarthArXiv (https://doi.org/10.31223/example.00419). No related manuscripts from our group are currently under consideration or in press at any other journal. All authors have reviewed and approved the submitted manuscript, and the authors declare no competing financial or non-financial interests. All sensor datasets and model code are available to editors and reviewers via the repository link in the Data Availability statement.
>
> Thank you for considering our manuscript. We look forward to your editorial assessment.
>
> Sincerely,  
> **Marta Alvarez**, Ph.D. (Corresponding author)  
> Institute for Hydrological Research, Meridian Polytechnic  
> 48 Riverfront Way, Clearview, 8042, Switzerland  
> E-mail: m.alvarez@meridian-poly.example

---

## 6. Pre-Delivery QA Checklist (`audit_correspondence.py --mode initial_cover_letter`)

Before delivering any initial submission cover letter `.docx`, verify **all 10 gates** pass with `FAIL == 0`:

1. **Strict 1-Page Render Gate**: Convert `.docx` to PDF/PNG and confirm `page_count == 1` with balanced margins and zero orphaned signature spillover.
2. **Font Purity & Size Gate (`FONT-01`, `FONT-02`, `SIZE-01`)**: `100%` `Times New Roman` across all four XML font slots and every run; uniform `11.0 pt` (`sz="22"`) throughout.
3. **Color, Highlight & Shading Gate (`COLOR-01`, `HL-01`, `SHD-01`)**: Pure `#000000` ink only; `0` `<w:highlight>` runs (including spaces); `0` `<w:shd>` shading nodes.
4. **Package & Spacer Hygiene Gate (`XML-01`–`XML-03`, `BLANK-01`, `BLANK-02`)**: Valid ZIP/XML, `0` comments, `0` tracked changes, `0` empty spacer paragraphs, `0` trailing spaces.
5. **Alignment & Indentation Gate**: `0.0 pt` first/left/hanging indent on all paragraphs; `jc="both"` on Parts 3, 4A–4C, 5, and Closing sentence; `jc="left"` on Date, Header, Salutation, optional Part 4D, Sign-off, and Signature lines.
6. **Word-Count Budget Gate (`BUDGET-01`)**: Total words within `320–430` target (clean automated pass `250–460`; hard fail `< 180` or `> 550`).
7. **6-Part Completeness Gate (`STRUCT-01`)**: Verified Date/Header, comma Salutation, Opening Statement (category + quoted title + italicized journal), Scientific Value with `>= 1` unit-bearing quantitative result + Specific Journal Fit, Declarations (originality, exclusivity/preprint accuracy, co-author approval, competing interests), and Closing + Signature with email.
8. **Anti-AI, Stance & Register Gate (`STANCE-01`–`STANCE-03`, `HYG-01`)**: Zero flattery, zero hype clichés, zero causal overclaiming, zero contractions.
9. **Placeholder, Code & Path Leak Gate (`HYG-02`–`HYG-04`, `PRIV-01`)**: Zero `[INSERT]`/`TBD`/`_____` blanks, zero internal codes or underscore variables, zero CJK/full-width punctuation leaks, zero em dashes inserting clauses, zero local filesystem paths.
10. **Factual Parity Gate**: Quoted title, article category, journal name, author names, and every quantitative value/unit match the manuscript source verbatim.
