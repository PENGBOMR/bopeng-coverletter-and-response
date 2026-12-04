# Synthetic Exemplar Bank and Ready-to-Run JSON Payloads

All exemplars and JSON payloads in this reference bank are **100% synthetic**. Every author name, editor name, institution, address, email, phone number, manuscript ID, journal title, dataset, and quantitative value is fictional and created strictly to illustrate submission-ready correspondence for `bopeng-coverletter-and-response` (V1.0).

Every exemplar below conforms to `./typography_and_layout_spec.md`, `./initial_cover_letter_guide.md`, `./revision_cover_letter_guide.md`, and `./response_to_reviewers_guide.md`, and is calibrated to pass `scripts/audit_correspondence.py` cleanly (`STATUS: READY`, zero apologies, zero AI clichés, zero contractions, zero em dashes, zero internal codes, and real en dashes on numeric and line ranges). Every JSON payload below is directly executable via `scripts/build_correspondence_docx.py` (`--print-schema <mode>` verified).

### Inline Markup and Scientific Notation Inside JSON Payloads (`scripts/build_correspondence_docx.py`)

Prose fields in the JSON examples below use the inline formatting supported natively by `scripts/build_correspondence_docx.py`:
- `**text**` renders **bold**;
- `*text*` renders *italic* (journal names, binomials, statistical symbols);
- `***text***` renders ***bold italic***;
- `^{text}` and `_{text}` render superscript and subscript (or use real Unicode scientific superscripts, subscripts, signs, and en dashes directly inside JSON strings such as `kg N ha⁻¹`, `mg N L⁻¹`, `R²`, `±`, `2005–2020`, `Lines 164–172`, which render cleanly in `Times New Roman`).

---

## Exemplar 1: Initial Submission Cover Letter (~370 Words, 1 Page)

**Scenario**: Initial submission of an original Research Article synthesizing 16-year nitrate export records across 42 temperate agricultural and forested catchments.  
**Target Mode**: `initial_cover_letter` (`11.0 pt` Times New Roman, A4 default or `--paper letter`, `72/90 pt` wide-side margins or `72 pt` standard margins, pure `#000000`, strictly 1 page).

> 15 October 2026
>
> Prof. Henrik Lindholm
> Editor-in-Chief
> *Journal of Catchment Biogeochemistry*
>
> Dear Prof. Lindholm,
>
> We wish to submit our Research Article, titled "Snowmelt partitioning accounts for interannual nitrate export across temperate agricultural catchments," for consideration for publication in *Journal of Catchment Biogeochemistry*. The manuscript is co-authored by Lin Wei, Marta Alvarez, and David Okafor.
>
> Watershed nitrogen models often estimate annual nitrate export from warm-season grab samples and assume linear scaling with annual precipitation. Because continuous cold-season hydrochemical observations are scarce, how winter snowpack and spring thaw timing change full-year export across agricultural basins remains poorly constrained. Here, we compiled 16 years of daily discharge and flow-weighted nitrate records (2005–2020) across 42 temperate catchments spanning forest, mixed-use, and tile-drained cropland landscapes, combining seasonal mass-balance partitioning with random forest modeling and 50 km spatial block cross-validation.
>
> Across all 42 monitored catchments, spring snowmelt accounted for 61% of annual nitrate export, averaging 12.1 ± 1.9 kg N ha⁻¹ during the thaw period. Cropland-dominated basins exported 2.4 times more spring nitrate than forested reference basins, with flow-weighted peak concentrations reaching 4.2 ± 0.6 mg N L⁻¹ versus 0.9 ± 0.3 mg N L⁻¹. Spatial block cross-validation explained 54% of out-of-cluster variance (RMSE = 2.6 kg N ha⁻¹), showing that nonlinear interactions between winter snow water equivalent and tile-drainage fraction are strongly associated with interannual export spikes.
>
> These results speak directly to readers of *Journal of Catchment Biogeochemistry* studying seasonal nutrient loading, agricultural drainage hydrology, and winter climate impacts on water quality. By releasing the harmonized 42-catchment dataset alongside explicit spatial validation intervals, the study provides a reproducible empirical basis for regional watershed nutrient budgeting.
>
> This manuscript is original, has not been published elsewhere, and is not under consideration by another journal. All authors have reviewed and approved the final manuscript and agree to its submission to *Journal of Catchment Biogeochemistry*. The authors declare no competing interests, financial or non-financial. All compiled records and analysis scripts are openly archived as detailed in the Data Availability statement.
>
> Thank you for considering our manuscript for publication. We look forward to your editorial decision.
>
> Sincerely,
> Lin Wei, Ph.D. (Corresponding author)
> Department of Earth System Science, Horizon University
> 120 Meridian Avenue, Northbridge, NB 40210, Canada
> E-mail: l.wei@horizon-univ.example
> Tel: +1-555-019-4821

### Ready-to-Run JSON Payload (`initial_cover_letter.json`)

```json
{
  "mode": "initial_cover_letter",
  "paper": "a4",
  "margins": "wide_sides",
  "font_size_pt": 11.0,
  "metadata": {
    "author": "Lin Wei",
    "title": "Initial Submission Cover Letter"
  },
  "date": "15 October 2026",
  "recipient": {
    "name": "Prof. Henrik Lindholm",
    "role": "Editor-in-Chief",
    "journal": "Journal of Catchment Biogeochemistry"
  },
  "salutation": "Dear Prof. Lindholm,",
  "opening": "We wish to submit our Research Article, titled \"Snowmelt partitioning accounts for interannual nitrate export across temperate agricultural catchments,\" for consideration for publication in *Journal of Catchment Biogeochemistry*. The manuscript is co-authored by Lin Wei, Marta Alvarez, and David Okafor.",
  "body_paragraphs": [
    "Watershed nitrogen models often estimate annual nitrate export from warm-season grab samples and assume linear scaling with annual precipitation. Because continuous cold-season hydrochemical observations are scarce, how winter snowpack and spring thaw timing change full-year export across agricultural basins remains poorly constrained. Here, we compiled 16 years of daily discharge and flow-weighted nitrate records (2005–2020) across 42 temperate catchments spanning forest, mixed-use, and tile-drained cropland landscapes, combining seasonal mass-balance partitioning with random forest modeling and 50 km spatial block cross-validation.",
    "Across all 42 monitored catchments, spring snowmelt accounted for 61% of annual nitrate export, averaging 12.1 ± 1.9 kg N ha⁻¹ during the thaw period. Cropland-dominated basins exported 2.4 times more spring nitrate than forested reference basins, with flow-weighted peak concentrations reaching 4.2 ± 0.6 mg N L⁻¹ versus 0.9 ± 0.3 mg N L⁻¹. Spatial block cross-validation explained 54% of out-of-cluster variance (RMSE = 2.6 kg N ha⁻¹), showing that nonlinear interactions between winter snow water equivalent and tile-drainage fraction are strongly associated with interannual export spikes.",
    "These results speak directly to readers of *Journal of Catchment Biogeochemistry* studying seasonal nutrient loading, agricultural drainage hydrology, and winter climate impacts on water quality. By releasing the harmonized 42-catchment dataset alongside explicit spatial validation intervals, the study provides a reproducible empirical basis for regional watershed nutrient budgeting."
  ],
  "declarations": "This manuscript is original, has not been published elsewhere, and is not under consideration by another journal. All authors have reviewed and approved the final manuscript and agree to its submission to *Journal of Catchment Biogeochemistry*. The authors declare no competing interests, financial or non-financial. All compiled records and analysis scripts are openly archived as detailed in the Data Availability statement.",
  "closing": "Thank you for considering our manuscript for publication. We look forward to your editorial decision.",
  "sign_off": "Sincerely,",
  "signature": {
    "name": "Lin Wei",
    "title": "Ph.D.",
    "corresponding": true,
    "affiliation": "Department of Earth System Science, Horizon University",
    "address": "120 Meridian Avenue, Northbridge, NB 40210, Canada",
    "email": "l.wei@horizon-univ.example",
    "tel": "+1-555-019-4821"
  }
}
```

```bash
python scripts/build_correspondence_docx.py \
  --input initial_cover_letter.json \
  --output Cover_Letter_Initial.docx \
  --mode initial_cover_letter \
  --paper a4

python scripts/audit_correspondence.py \
  --mode initial_cover_letter \
  Cover_Letter_Initial.docx
```

---

## Exemplar 2A: Concise Minor Revision Cover Letter (~170 Words, Tier 1, 1 Page)

**Scenario**: Clean second-round or minor revision with synchronized deliverables and no disputed methodological issues. Replace synthetic Manuscript ID placeholder `JCBG-D-26-00412` with the journal-assigned identifier.  
**Target Mode**: `revision_cover_letter` (Tier 1 concise style, `12.0 pt` Times New Roman, A4, `72/90 pt` wide-side margins, pure `#000000`, strictly 1 page).

> **JCBG-D-26-00412: Snowmelt partitioning accounts for interannual nitrate export across temperate agricultural catchments**
>
> Dear Editor and Reviewers,
>
> Thank you for your careful and constructive evaluation of our manuscript. We have revised the manuscript to address every comment raised during review and synchronized the main text, figures, tables, and supplementary material accordingly. All concentration units, cross-references, and citation formatting have also been verified across the revised submission package.
>
> Here, we enclose six files documenting the revision: 1) highlights; 2) graphical abstract; 3) revised manuscript (clean copy); 4) revised manuscript with tracked changes; 5) updated high-resolution figures and supplementary tables; and 6) point-by-point response to the reviewers' comments (submitted as a separate file).
>
> All authors have reviewed and approved the revised manuscript, and our authorship, funding, and competing-interest declarations remain unchanged. Thank you for reconsidering this manuscript for publication in *Journal of Catchment Biogeochemistry*.
>
> Yours sincerely,
> Lin Wei
> On behalf of all authors
> Department of Earth System Science, Horizon University
> 120 Meridian Avenue, Northbridge, NB 40210, Canada
> E-mail: l.wei@horizon-univ.example

### Ready-to-Run JSON Payload (`revision_cover_letter_minor.json`)

```json
{
  "mode": "revision_cover_letter",
  "paper": "a4",
  "margins": "wide_sides",
  "font_size_pt": 12.0,
  "metadata": {
    "author": "Lin Wei",
    "title": "Minor Revision Cover Letter"
  },
  "header_banner": "JCBG-D-26-00412: Snowmelt partitioning accounts for interannual nitrate export across temperate agricultural catchments",
  "salutation": "Dear Editor and Reviewers,",
  "opening": "Thank you for your careful and constructive evaluation of our manuscript. We have revised the manuscript to address every comment raised during review and synchronized the main text, figures, tables, and supplementary material accordingly. All concentration units, cross-references, and citation formatting have also been verified across the revised submission package.",
  "package_files_intro": "Here, we enclose six files documenting the revision:",
  "package_files": [
    "highlights",
    "graphical abstract",
    "revised manuscript (clean copy)",
    "revised manuscript with tracked changes",
    "updated high-resolution figures and supplementary tables",
    "point-by-point response to the reviewers' comments (submitted as a separate file)"
  ],
  "closing": "All authors have reviewed and approved the revised manuscript, and our authorship, funding, and competing-interest declarations remain unchanged. Thank you for reconsidering this manuscript for publication in *Journal of Catchment Biogeochemistry*.",
  "sign_off": "Yours sincerely,",
  "signature": {
    "name": "Lin Wei",
    "on_behalf": "On behalf of all authors",
    "affiliation": "Department of Earth System Science, Horizon University",
    "address": "120 Meridian Avenue, Northbridge, NB 40210, Canada",
    "email": "l.wei@horizon-univ.example"
  }
}
```

---

## Exemplar 2B: Substantive Major Revision Cover Letter (~310 Words, Tier 2, 1 Page)

**Scenario**: First major revision (`R1`) with a numerical table correction, new 50 km spatial block cross-validation, explicit temporal/soil predictor boundaries, a linear benchmark comparison, and one calm editor-facing scope note explaining why a new multi-year isotope campaign was declined on study-design grounds. Replace synthetic Manuscript ID placeholder `JCBG-D-26-00412` and editor surname with verified submission details.  
**Target Mode**: `revision_cover_letter` (Tier 2 substantive style, `12.0 pt` Times New Roman, A4, `72/90 pt` wide-side margins, pure `#000000`, 1-page target, Editor-only salutation). *(If the journal shares cover letters with reviewers, switch the salutation to `Dear Editor and Reviewers,` and omit the single editor-only scope sentence.)*

> **Re: Revision of Manuscript JCBG-D-26-00412**
> **Title: Snowmelt partitioning accounts for interannual nitrate export across temperate agricultural catchments**
> **Journal:** *Journal of Catchment Biogeochemistry*
>
> Dear Prof. Lindholm,
>
> Thank you for your careful and constructive evaluation. We submit our revised manuscript to *Journal of Catchment Biogeochemistry* together with point-by-point responses addressing every review comment across the text, figures, tables, and Supplementary Information.
>
> The primary substantive revisions are summarized below:
>
> 1. **Harmonized spring flux calculation:** We corrected a discharge scaling error affecting three northern catchments in Table 2. Recomputing those rows confirmed a mean spring nitrate export of 12.1 ± 1.9 kg N ha⁻¹ across all 42 basins, matching the Abstract without changing the land-use ranking.
>
> 2. **Spatial validation and linear benchmark:** We added five-fold spatial block cross-validation across 50 km clusters (Section 2.4; Table S3) and benchmarked linear mixed-effects regression on identical folds (Table S4), confirming higher accuracy for random forest across nonlinear cropland responses.
>
> 3. **Predictor windows and static baseline:** We specified the 2005–2020 climate averaging window and 2018 soil baseline in Section 2.2 and consolidated extrapolation bounds once in Section 4.4.
>
> 4. **Unit consistency and mechanistic scope:** We fixed the concentration unit in Section 3.2, audited Figure 3 labels, and confirmed that denitrification stays framed as literature context.
>
> The following files are included in this revision package: 1) revised manuscript (clean copy); 2) revised manuscript with tracked changes; 3) standalone point-by-point response letters; and 4) updated figures and supplementary tables.
>
> One comment requested a three-year dual-isotope field campaign; because this study synthesizes existing multi-year gauging records across 42 catchments, we retained the observational synthesis scope and stated this boundary explicitly in the Discussion. All authors approve the revision, declarations remain unchanged, and we respectfully request reconsideration for publication in *Journal of Catchment Biogeochemistry*.
>
> Yours sincerely,
> Lin Wei
> On behalf of all authors
> Department of Earth System Science, Horizon University
> 120 Meridian Avenue, Northbridge, NB 40210, Canada
> E-mail: l.wei@horizon-univ.example

### Ready-to-Run JSON Payload (`revision_cover_letter_major.json`)

```json
{
  "mode": "revision_cover_letter",
  "paper": "a4",
  "margins": "wide_sides",
  "font_size_pt": 12.0,
  "metadata": {
    "author": "Lin Wei",
    "title": "Major Revision Cover Letter"
  },
  "manuscript_id": "JCBG-D-26-00412",
  "manuscript_title": "Snowmelt partitioning accounts for interannual nitrate export across temperate agricultural catchments",
  "journal": "Journal of Catchment Biogeochemistry",
  "salutation": "Dear Prof. Lindholm,",
  "opening": "Thank you for your careful and constructive evaluation. We submit our revised manuscript to *Journal of Catchment Biogeochemistry* together with point-by-point responses addressing every review comment across the text, figures, tables, and Supplementary Information.",
  "major_changes_intro": "The primary substantive revisions are summarized below:",
  "major_changes": [
    {
      "label": "Harmonized spring flux calculation",
      "detail": "We corrected a discharge scaling error affecting three northern catchments in Table 2. Recomputing those rows confirmed a mean spring nitrate export of 12.1 ± 1.9 kg N ha⁻¹ across all 42 basins, matching the Abstract without changing the land-use ranking."
    },
    {
      "label": "Spatial validation and linear benchmark",
      "detail": "We added five-fold spatial block cross-validation across 50 km clusters (Section 2.4; Table S3) and benchmarked linear mixed-effects regression on identical folds (Table S4), confirming higher accuracy for random forest across nonlinear cropland responses."
    },
    {
      "label": "Predictor windows and static baseline",
      "detail": "We specified the 2005–2020 climate averaging window and 2018 soil baseline in Section 2.2 and consolidated extrapolation bounds once in Section 4.4."
    },
    {
      "label": "Unit consistency and mechanistic scope",
      "detail": "We fixed the concentration unit in Section 3.2, audited Figure 3 labels, and confirmed that denitrification stays framed as literature context."
    }
  ],
  "package_files_intro": "The following files are included in this revision package:",
  "package_files": [
    "revised manuscript (clean copy)",
    "revised manuscript with tracked changes",
    "standalone point-by-point response letters",
    "updated figures and supplementary tables"
  ],
  "closing": "One comment requested a three-year dual-isotope field campaign; because this study synthesizes existing multi-year gauging records across 42 catchments, we retained the observational synthesis scope and stated this boundary explicitly in the Discussion. All authors approve the revision, declarations remain unchanged, and we respectfully request reconsideration for publication in *Journal of Catchment Biogeochemistry*.",
  "sign_off": "Yours sincerely,",
  "signature": {
    "name": "Lin Wei",
    "on_behalf": "On behalf of all authors",
    "affiliation": "Department of Earth System Science, Horizon University",
    "address": "120 Meridian Avenue, Northbridge, NB 40210, Canada",
    "email": "l.wei@horizon-univ.example"
  }
}
```

```bash
python scripts/build_correspondence_docx.py \
  --input revision_cover_letter_major.json \
  --output Cover_Letter_Revision_R1.docx \
  --mode revision_cover_letter

python scripts/audit_correspondence.py \
  --mode revision_cover_letter \
  Cover_Letter_Revision_R1.docx
```

---

## Exemplar 3: Point-by-Point Response to Reviewers Excerpt (Level A, Level B, Level C, and Tier 3 Pushback)

**Scenario**: Complete reviewer-ready excerpt for synthetic Manuscript `JCBG-D-26-00412` demonstrating all four operational archetypes in one cohesive sequence:
- **Summary of major changes** three-line table (optional top anchor for combined mode; omit cross-reviewer columns when generating standalone per-reviewer files);
- **Comment 1 (Level A, Tier 1 + Tier 2)**: Calm numerical correction with zero apologies, 50 km spatial block cross-validation check, exact Word-verified line references (`Lines 164–172`, `Lines 214–219`), complete verbatim quotations, compact three-line diagnostic table (`Table R2`), and bounded scientific close;
- **Comment 2 (Level B, Tier 2)**: Focused 3-move methodological clarification with exact line reference (`Lines 128–136`) and complete verbatim quote;
- **Comment 3 (Level C, Tier 1)**: Crisp 3-move unit correction (`mg L⁻¹ yr⁻¹` to `mg N L⁻¹`) with exact line reference (`Lines 286–289`) and complete-sentence quote;
- **Comment 4 (Tier 3 Calibrated Pushback, Level A/B)**: Polite, firm, evidence-backed pushback with zero apologies and zero time or funding excuses, declining an out-of-scope dual-isotope field campaign on design-scope grounds while retaining random forest over linear mixed-effects regression using direct spatial cross-validation numbers (`Supplementary Table S4`).

**Rendered Word Visual Contract (`--blue-theme modern`)**: Reviewer comments in **`10.5 pt` `#000000` Bold**; inline **`Response: `** in **`10.5 pt` `#002FFE` Bold**; author reply prose in **`10.5 pt` `#002FFE` Regular**; quote location labels in **`#002FFE` Bold**; verbatim manuscript quotations in **`9.0–9.5 pt` `#002FFE` Italic** (indented `18 pt` left, `9.0 pt` right); three-line tables in **`#000000`** with `1.0 pt` outer rules, `0.75 pt` header divider, zero vertical/body rules, and pure white fill.

---

### Document Title and Summary Table Preview

**Point-by-Point Response to Reviewers**  
**Manuscript ID:** JCBG-D-26-00412  
**Title:** Snowmelt partitioning accounts for interannual nitrate export across temperate agricultural catchments  
**Journal:** *Journal of Catchment Biogeochemistry*  
**Revision Stage:** Major Revision (Round 1)

**Summary of major changes**

**Table R1.** Overview of principal manuscript revisions completed in response to peer review.

| Change | Location in revised manuscript | Revision scope | Evidence in this response |
|---|---|---|---|
| Corrected discharge unit conversion in Table 2 and aligned catchment spring flux total | Results Section 3.1, Lines 214–219; Table 2 | Numerical verification | Comment 1 |
| Added 50 km spatial block cross-validation benchmark alongside random ten-fold validation | Methods Section 2.4, Lines 164–172; Table S3 | Extrapolation accuracy | Comment 1 (Table R2) |
| Specified 2005–2020 climate averaging window and 2018 static soil baseline | Methods Section 2.2, Lines 128–136 | Methodological clarity | Comment 2 |
| Corrected nitrate concentration unit and audited all figure labels | Results Section 3.2, Lines 286–289; Fig. 3 | Editorial precision | Comment 3 |
| Benchmarked linear mixed-effects regression on identical spatial folds | Methods Section 2.4, Lines 173–177; Table S4 | Model selection | Comment 4 |

*Note: All line numbers correspond to the continuous line-numbered final clean revised manuscript.*

---

### Response to Reviewer #1

#### General Comment

> **The manuscript compiles a useful multi-watershed nitrate export dataset across temperate basins, but several numerical, validation, and modeling issues require revision before publication.**
>
> **Response:** Thank you for the detailed evaluation of our dataset compilation and modeling workflow. Below we address every comment in order with verified continuous line numbers, complete quotations from the final clean manuscript, and compact diagnostic comparisons.

#### Comment 1 (Level A: Tier 1 Genuine Error + Tier 2 Spatial Validation Check)

> **Comment 1: Table 2 reports a mean spring nitrate flux of 14.8 kg N ha-1, whereas the Abstract reports 12.1 kg N ha-1 for the same period. In addition, random cross-validation R2 may overestimate predictive accuracy in unsampled basins.**
>
> **Response:** We audited the seasonal aggregation script and identified a discharge unit-scaling error affecting three northern catchments in Table 2, where daily runoff volume was multiplied by 0.864 instead of 0.0864. Recomputing those rows with the verified conversion factor yields a mean spring nitrate flux of 12.1 ± 1.9 kg N ha⁻¹ across all 42 monitored catchments, which matches the Abstract exactly and leaves the export ranking among cropland, mixed-use, and forested basins unchanged.
>
> To evaluate transferability beyond monitored watersheds, we also added five-fold spatial block cross-validation grouped by 50 km hydrological clusters alongside the original random ten-fold validation (Supplementary Table S3). Spatial block cross-validation produced R² = 0.54 (RMSE = 2.6 kg N ha⁻¹, MAE = 2.0 kg N ha⁻¹), compared with R² = 0.71 (RMSE = 1.9 kg N ha⁻¹, MAE = 1.4 kg N ha⁻¹) under random validation. We updated Table 2, harmonized the summary flux in Results Section 3.1 (Lines 214–219), and added both validation schemes and the resulting out-of-cluster uncertainty boundary to Methods Section 2.4 (Lines 164–172) and Discussion Limitations (Lines 398–404).
>
> **Revised manuscript, Section 2.4, Lines 164–172:**
> *“Model transferability to unsampled basins was evaluated using five-fold spatial block cross-validation grouped by 50 km hydrological clusters alongside random ten-fold cross-validation. Random cross-validation achieved R² = 0.71 (RMSE = 1.9 kg N ha⁻¹), whereas spatial block cross-validation achieved R² = 0.54 (RMSE = 2.6 kg N ha⁻¹; Table S3).”*
>
> **Revised manuscript, Section 3.1, Lines 214–219:**
> *“Across all 42 monitored catchments, mean spring nitrate export was 12.1 ± 1.9 kg N ha⁻¹, accounting for 61% of annual nitrogen loss (Table 2). Cropland-dominated basins exported 2.4 times more nitrate during snowmelt than forested reference basins.”*
>
> **Table R2.** Comparison of random ten-fold and 50 km spatial block cross-validation performance for spring nitrate export models (n = 42 catchments).
>
> | Validation scheme | Predictive R² | RMSE (kg N ha⁻¹) | MAE (kg N ha⁻¹) |
> |---|---:|---:|---:|
> | Random ten-fold cross-validation | 0.71 | 1.9 | 1.4 |
> | 50 km spatial block cross-validation | 0.54 | 2.6 | 2.0 |
>
> *Note: Catchment-level residual diagnostics are reported in Supplementary Table S3.*
>
> The revised results therefore anchor catchment nitrate budgets to verified flux totals while explicitly quantifying the wider prediction interval expected for unsampled watershed clusters.

#### Comment 2 (Level B: Tier 2 Methodological Clarity)

> **Comment 2: Section 2.2 does not specify how long-term climate predictors were aligned in time with the 2005-2020 stream-chemistry records, nor whether soil drainage class was held static.**
>
> **Response:** The original Methods section omitted the temporal averaging window for meteorological covariates and did not state the static soil baseline explicitly. All meteorological predictors (mean annual air temperature, peak snow water equivalent, and spring precipitation intensity) were averaged across 2005–2020 to match the stream-chemistry monitoring period exactly. Topographic slope and soil drainage class were extracted from the 2018 national soil survey grid and treated as static catchment attributes across the 16-year record. We added both specifications directly to Methods Section 2.2 (Lines 128–136) by tightening adjacent descriptive wording so paragraph length remained unchanged, and consolidated the static-soil assumption once in Discussion Section 4.4 (Lines 405–408).
>
> **Revised manuscript, Section 2.2, Lines 128–136:**
> *“Climate predictors (mean annual air temperature, peak snow water equivalent, and spring precipitation intensity) were averaged over 2005–2020 to match the stream-chemistry record. Topographic slope and soil drainage class were taken from the 2018 national soil survey grid and treated as static baseline properties across the 16-year monitoring window.”*

#### Comment 3 (Level C: Tier 1 Unit Correction)

> **Comment 3: Line 287 uses "mg L-1 yr-1" for nitrate concentration, which is a flux-rate unit rather than a concentration unit.**
>
> **Response:** We corrected the unit at Line 287 from mg L⁻¹ yr⁻¹ to mg N L⁻¹ and audited all concentration labels across Results Section 3.2 and Figure 3 for unit consistency.
>
> **Revised manuscript, Section 3.2, Lines 286–289:**
> *“Mean flow-weighted nitrate concentration during peak snowmelt reached 4.2 ± 0.6 mg N L⁻¹ in tile-drained basins, compared with 0.9 ± 0.3 mg N L⁻¹ in forested headwaters (Fig. 3).”*

#### Comment 4 (Tier 3 Calibrated Evidence-Backed Pushback: Zero Apologies, Zero Time or Funding Excuses)

> **Comment 4: The authors should add a three-year dual-isotope (15N and 18O) tracer campaign across representative watersheds to prove directly that microbial denitrification drives summer nitrate retention, and replace the random forest model with a linear mixed-effects regression.**
>
> **Response:** Dual-isotope tracing can partition biological denitrification from hydrological dilution directly, which addresses a mechanistic process outside the observational synthesis scope of this study. Our analysis is designed to quantify multi-year catchment nitrate export across 42 existing gauging stations using standardized discharge, water-chemistry, and climate records rather than to measure pathway-specific microbial transformations directly. Consistent with this design boundary, we retained the observational synthesis scope and confirmed that Discussion Section 4.3 frames summer denitrification strictly as literature-supported context rather than a directly measured process (Lines 362–367).
>
> Regarding model architecture, we evaluated a linear mixed-effects model with hydrological-cluster random intercepts on the identical 50 km spatial block cross-validation folds used for random forest (Supplementary Table S4). Because snowmelt nitrate export responds nonlinearly to interactions between winter snow water equivalent and tile-drainage fraction, the linear mixed-effects benchmark yielded substantially lower spatial predictive accuracy (R² = 0.31, RMSE = 3.4 kg N ha⁻¹) than random forest (R² = 0.54, RMSE = 2.6 kg N ha⁻¹) and left systematic residual curvature above 40% cropland cover. We therefore retained random forest as the primary predictive model and summarized the linear benchmark in Methods Section 2.4 (Lines 173–177) and Supplementary Table S4.
>
> **Revised manuscript, Section 2.4, Lines 173–177:**
> *“A linear mixed-effects benchmark evaluated on the same 50 km spatial folds yielded lower predictive accuracy (R² = 0.31, RMSE = 3.4 kg N ha⁻¹; Table S4) because export responses were nonlinear across high-cropland basins; random forest was therefore retained for primary spatial estimates.”*
>
> This benchmark documents the empirical basis for retaining the nonlinear model while keeping mechanistic interpretation strictly bounded to the measured catchment dataset.

---

### Ready-to-Run JSON Payload (`response_to_reviewer_1.json`)

The JSON payload below matches `scripts/build_correspondence_docx.py --mode response_to_reviewers` verbatim. For a combined multi-reviewer document, append additional reviewer objects inside `"sections"` with `"page_break_before": true` on each new reviewer section. For mutually blind standalone uploads, keep one reviewer per JSON file and run `scripts/audit_correspondence.py` with `--isolated-reviewer --reviewer-num 1`.

```json
{
  "mode": "response_to_reviewers",
  "paper": "a4",
  "margins": "wide_sides",
  "blue_theme": "modern",
  "quote_size_pt": 9.0,
  "metadata": {
    "author": "Lin Wei",
    "title": "Point-by-Point Response to Reviewer 1"
  },
  "title": "Point-by-Point Response to Reviewers",
  "manuscript_id": "JCBG-D-26-00412",
  "manuscript_title": "Snowmelt partitioning accounts for interannual nitrate export across temperate agricultural catchments",
  "journal": "Journal of Catchment Biogeochemistry",
  "revision_round": "Major Revision (Round 1)",
  "opening_note": [
    "Thank you for the constructive evaluation of our manuscript (JCBG-D-26-00412). Every comment has been addressed below with verified continuous line references from the final clean manuscript, complete verbatim quotations, and compact diagnostic tables."
  ],
  "summary_of_major_changes": {
    "heading": "Summary of major changes",
    "caption": "Table R1. Overview of principal manuscript revisions completed in response to peer review.",
    "headers": [
      "Change",
      "Location in revised manuscript",
      "Revision scope",
      "Evidence in this response"
    ],
    "rows": [
      [
        "Corrected discharge unit conversion in Table 2 and aligned catchment spring flux total",
        "Results Section 3.1, Lines 214–219; Table 2",
        "Numerical verification",
        "Comment 1"
      ],
      [
        "Added 50 km spatial block cross-validation benchmark alongside random ten-fold validation",
        "Methods Section 2.4, Lines 164–172; Table S3",
        "Extrapolation accuracy",
        "Comment 1 (Table R2)"
      ],
      [
        "Specified 2005–2020 climate averaging window and 2018 static soil baseline",
        "Methods Section 2.2, Lines 128–136",
        "Methodological clarity",
        "Comment 2"
      ],
      [
        "Corrected nitrate concentration unit and audited all figure labels",
        "Results Section 3.2, Lines 286–289; Fig. 3",
        "Editorial precision",
        "Comment 3"
      ],
      [
        "Benchmarked linear mixed-effects regression on identical spatial folds",
        "Methods Section 2.4, Lines 173–177; Table S4",
        "Model selection",
        "Comment 4"
      ]
    ],
    "col_widths_pct": [34, 28, 18, 20],
    "note": "All line numbers correspond to the continuous line-numbered final clean revised manuscript."
  },
  "sections": [
    {
      "heading": "Response to Reviewer #1",
      "page_break_before": true,
      "intro": "The manuscript compiles a useful multi-watershed nitrate export dataset across temperate basins, but several numerical, validation, and modeling issues require revision before publication.",
      "intro_response": "Thank you for the detailed evaluation of our dataset compilation and modeling workflow. Below we address every comment in order with verified continuous line numbers, complete quotations from the final clean manuscript, and compact diagnostic comparisons.",
      "comments": [
        {
          "id": "Comment 1",
          "comment": "Table 2 reports a mean spring nitrate flux of 14.8 kg N ha-1, whereas the Abstract reports 12.1 kg N ha-1 for the same period. In addition, random cross-validation R2 may overestimate predictive accuracy in unsampled basins.",
          "response": [
            "We audited the seasonal aggregation script and identified a discharge unit-scaling error affecting three northern catchments in Table 2, where daily runoff volume was multiplied by 0.864 instead of 0.0864. Recomputing those rows with the verified conversion factor yields a mean spring nitrate flux of 12.1 ± 1.9 kg N ha⁻¹ across all 42 monitored catchments, which matches the Abstract exactly and leaves the export ranking among cropland, mixed-use, and forested basins unchanged.",
            "To evaluate transferability beyond monitored watersheds, we also added five-fold spatial block cross-validation grouped by 50 km hydrological clusters alongside the original random ten-fold validation (Supplementary Table S3). Spatial block cross-validation produced R² = 0.54 (RMSE = 2.6 kg N ha⁻¹, MAE = 2.0 kg N ha⁻¹), compared with R² = 0.71 (RMSE = 1.9 kg N ha⁻¹, MAE = 1.4 kg N ha⁻¹) under random validation. We updated Table 2, harmonized the summary flux in Results Section 3.1 (Lines 214–219), and added both validation schemes and the resulting out-of-cluster uncertainty boundary to Methods Section 2.4 (Lines 164–172) and Discussion Limitations (Lines 398–404)."
          ],
          "quotes": [
            {
              "location": "Revised manuscript, Section 2.4, Lines 164–172",
              "text": "Model transferability to unsampled basins was evaluated using five-fold spatial block cross-validation grouped by 50 km hydrological clusters alongside random ten-fold cross-validation. Random cross-validation achieved R² = 0.71 (RMSE = 1.9 kg N ha⁻¹), whereas spatial block cross-validation achieved R² = 0.54 (RMSE = 2.6 kg N ha⁻¹; Table S3)."
            },
            {
              "location": "Revised manuscript, Section 3.1, Lines 214–219",
              "text": "Across all 42 monitored catchments, mean spring nitrate export was 12.1 ± 1.9 kg N ha⁻¹, accounting for 61% of annual nitrogen loss (Table 2). Cropland-dominated basins exported 2.4 times more nitrate during snowmelt than forested reference basins."
            }
          ],
          "tables": [
            {
              "caption": "Table R2. Comparison of random ten-fold and 50 km spatial block cross-validation performance for spring nitrate export models (n = 42 catchments).",
              "headers": [
                "Validation scheme",
                "Predictive R²",
                "RMSE (kg N ha⁻¹)",
                "MAE (kg N ha⁻¹)"
              ],
              "rows": [
                ["Random ten-fold cross-validation", "0.71", "1.9", "1.4"],
                ["50 km spatial block cross-validation", "0.54", "2.6", "2.0"]
              ],
              "col_widths_pct": [46, 16, 19, 19],
              "note": "Catchment-level residual diagnostics are reported in Supplementary Table S3."
            }
          ],
          "figures": [],
          "closing": "The revised results therefore anchor catchment nitrate budgets to verified flux totals while explicitly quantifying the wider prediction interval expected for unsampled watershed clusters."
        },
        {
          "id": "Comment 2",
          "comment": "Section 2.2 does not specify how long-term climate predictors were aligned in time with the 2005-2020 stream-chemistry records, nor whether soil drainage class was held static.",
          "response": [
            "The original Methods section omitted the temporal averaging window for meteorological covariates and did not state the static soil baseline explicitly. All meteorological predictors (mean annual air temperature, peak snow water equivalent, and spring precipitation intensity) were averaged across 2005–2020 to match the stream-chemistry monitoring period exactly. Topographic slope and soil drainage class were extracted from the 2018 national soil survey grid and treated as static catchment attributes across the 16-year record. We added both specifications directly to Methods Section 2.2 (Lines 128–136) by tightening adjacent descriptive wording so paragraph length remained unchanged, and consolidated the static-soil assumption once in Discussion Section 4.4 (Lines 405–408)."
          ],
          "quotes": [
            {
              "location": "Revised manuscript, Section 2.2, Lines 128–136",
              "text": "Climate predictors (mean annual air temperature, peak snow water equivalent, and spring precipitation intensity) were averaged over 2005–2020 to match the stream-chemistry record. Topographic slope and soil drainage class were taken from the 2018 national soil survey grid and treated as static baseline properties across the 16-year monitoring window."
            }
          ],
          "tables": [],
          "figures": []
        },
        {
          "id": "Comment 3",
          "comment": "Line 287 uses \"mg L-1 yr-1\" for nitrate concentration, which is a flux-rate unit rather than a concentration unit.",
          "response": [
            "We corrected the unit at Line 287 from mg L⁻¹ yr⁻¹ to mg N L⁻¹ and audited all concentration labels across Results Section 3.2 and Figure 3 for unit consistency."
          ],
          "quotes": [
            {
              "location": "Revised manuscript, Section 3.2, Lines 286–289",
              "text": "Mean flow-weighted nitrate concentration during peak snowmelt reached 4.2 ± 0.6 mg N L⁻¹ in tile-drained basins, compared with 0.9 ± 0.3 mg N L⁻¹ in forested headwaters (Fig. 3)."
            }
          ],
          "tables": [],
          "figures": []
        },
        {
          "id": "Comment 4",
          "comment": "The authors should add a three-year dual-isotope (15N and 18O) tracer campaign across representative watersheds to prove directly that microbial denitrification drives summer nitrate retention, and replace the random forest model with a linear mixed-effects regression.",
          "response": [
            "Dual-isotope tracing can partition biological denitrification from hydrological dilution directly, which addresses a mechanistic process outside the observational synthesis scope of this study. Our analysis is designed to quantify multi-year catchment nitrate export across 42 existing gauging stations using standardized discharge, water-chemistry, and climate records rather than to measure pathway-specific microbial transformations directly. Consistent with this design boundary, we retained the observational synthesis scope and confirmed that Discussion Section 4.3 frames summer denitrification strictly as literature-supported context rather than a directly measured process (Lines 362–367).",
            "Regarding model architecture, we evaluated a linear mixed-effects model with hydrological-cluster random intercepts on the identical 50 km spatial block cross-validation folds used for random forest (Supplementary Table S4). Because snowmelt nitrate export responds nonlinearly to interactions between winter snow water equivalent and tile-drainage fraction, the linear mixed-effects benchmark yielded substantially lower spatial predictive accuracy (R² = 0.31, RMSE = 3.4 kg N ha⁻¹) than random forest (R² = 0.54, RMSE = 2.6 kg N ha⁻¹) and left systematic residual curvature above 40% cropland cover. We therefore retained random forest as the primary predictive model and summarized the linear benchmark in Methods Section 2.4 (Lines 173–177) and Supplementary Table S4."
          ],
          "quotes": [
            {
              "location": "Revised manuscript, Section 2.4, Lines 173–177",
              "text": "A linear mixed-effects benchmark evaluated on the same 50 km spatial folds yielded lower predictive accuracy (R² = 0.31, RMSE = 3.4 kg N ha⁻¹; Table S4) because export responses were nonlinear across high-cropland basins; random forest was therefore retained for primary spatial estimates."
            }
          ],
          "tables": [],
          "figures": [],
          "closing": "This benchmark documents the empirical basis for retaining the nonlinear model while keeping mechanistic interpretation strictly bounded to the measured catchment dataset."
        }
      ]
    }
  ]
}
```

#### Optional Inline Figure Entry (`figures` Array Element)

To embed an approved revised figure locally under any comment in `response_to_reviewers`, populate that comment's `"figures"` array with a relative PNG or JPG/JPEG image path (aspect ratio is locked automatically from pixel headers by `scripts/build_correspondence_docx.py`):

```json
{
  "path": "figures/revised_fig2.png",
  "caption": "Figure R1. Revised Figure 2 showing spring snowmelt nitrate export across cropland, mixed-use, and forested reference catchments (n = 42).",
  "width_cm": 13.5,
  "max_height_cm": 18.0,
  "align": "center",
  "alt_text": "Revised Figure 2 comparing spring snowmelt nitrate export across catchment land-use classes"
}
```

```bash
# Build standalone mutually blind Response to Reviewer #1 (modern #002FFE default; use --blue-theme classic for #0070C0)
python scripts/build_correspondence_docx.py \
  --input response_to_reviewer_1.json \
  --output Response_to_Reviewer_1.docx \
  --mode response_to_reviewers \
  --blue-theme modern

# Audit standalone Response to Reviewer #1 with strict mutual reviewer blindness enabled
python scripts/audit_correspondence.py \
  --mode response_to_reviewers \
  --blue-theme modern \
  --isolated-reviewer \
  --reviewer-num 1 \
  Response_to_Reviewer_1.docx
```
