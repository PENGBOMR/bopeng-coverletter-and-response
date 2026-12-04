# Synthetic Exemplar Bank and Ready-to-Run JSON Payloads (`bopeng-coverletter-and-response` V1.1)

All exemplars and JSON payloads below are **100% synthetic** (fictional authors, editors, institutions, manuscript IDs, journals, datasets, and numbers) and calibrated to build cleanly via `scripts/build_correspondence_docx.py` and pass `scripts/audit_correspondence.py` with `STATUS: READY (FAIL=0, WARN=0)`. For exact CLI build, line-mapping, and audit commands, see `SKILL.md` Stages 4–5; for full typography specs, see [`typography_and_layout_spec.md`](typography_and_layout_spec.md).

Inline markup supported in prose fields: `**bold**`, `*italic*`, `***bold italic***`, `^{sup}`, `_{sub}` (or direct Unicode scientific notation such as `kg N ha⁻¹`, `R²`, `±`, `2005–2020`, `Lines 164–172`). Bare `_` stays literal so accidental code variables are caught by the auditor.

---

## Exemplar 1: Initial Submission Cover Letter (`initial_cover_letter.json`, ~370 Words, 1 Page)

**Scenario**: Original Research Article synthesizing 16-year nitrate export records across 42 temperate catchments (`11.0 pt` Times New Roman, A4, `#000000`, strictly 1 page).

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

---

## Exemplar 2A: Concise Minor Revision Cover Letter (`revision_cover_letter_minor.json`, Tier 1, ~170 Words, 1 Page)

**Scenario**: Clean second-round or minor revision with 1-to-1 synchronized file package (`12.0 pt` Times New Roman, A4, `#000000`, strictly 1 page).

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

## Exemplar 2B: Substantive Major Revision Cover Letter (`revision_cover_letter_major.json`, Tier 2, ~310 Words, 1 Page)

**Scenario**: First major revision (`R1`) with Mode B Editor-Only salutation, 4 numbered substantive upgrades, verified deliverables, and 1 calm editor-facing scope note explaining why a new multi-year isotope campaign was declined. *(For shared Mode A slots, switch salutation to `Dear Editor and Reviewers,` and omit the `One comment requested...` sentence.)*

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

---

## Exemplar 3: Point-by-Point Response to Reviewers (`response_to_reviewer_1.json`)

**Scenario**: Standalone mutually blind Response to Reviewer #1 combining all four archetypes in one verified payload:
- `summary_of_major_changes` three-line table (`Table R1`);
- **Comment 1 (Level A, Tier 1 + Tier 2)**: calm numerical correction, 50 km spatial block cross-validation check, two complete verbatim quote blocks, and compact three-line diagnostic table (`Table R2`);
- **Comment 2 (Level B, Tier 2)**: focused 3-move methodological clarification + verbatim quote;
- **Comment 3 (Level C, Tier 1)**: crisp 3-move unit correction + complete-sentence quote;
- **Comment 4 (Tier 3 Calibrated Pushback)**: calm, evidence-backed pushback declining an out-of-scope dual-isotope campaign on design-scope grounds while retaining random forest via spatial cross-validation benchmark (`Table S4`), with zero apologies and zero time/funding excuses.

*(For a combined multi-reviewer document, append additional reviewer objects inside `"sections"` with `"page_break_before": true`.)*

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

### Optional Inline Figure Entry (`figures` Array Element)

Populate any comment's `"figures"` array with a PNG or JPG/JPEG path (aspect ratio is locked automatically from file headers):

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
