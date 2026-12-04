# Typography, Page Setup, Color, Table & OOXML Layout Specification (`bopeng-coverletter-and-response` V1.0)

> **Authority**: Single Source of Truth for all WordprocessingML (`.docx`) formatting, typography, page geometry, color coding, spacing, indentation, alignment, three-line tables, inline image embedding, headers/footers, and package hygiene across all three document modes (`initial_cover_letter`, `revision_cover_letter`, and `response_to_reviewers`).  
> **Downstream Consumers**: `SKILL.md`, `references/initial_cover_letter_guide.md`, `references/revision_cover_letter_guide.md`, `references/response_to_reviewers_guide.md`, `scripts/build_correspondence_docx.py`, `scripts/audit_correspondence.py`, and `tests/test_correspondence_skill.py`.

---

## 1. Cross-Mode Quick-Reference Contract

Every script, prompt, and manual in this skill MUST quote and enforce these exact values without drift:

| Document Mode (`--mode`) | Paper Size & Margins (Default) | Font Lock (All 4 OOXML Slots) | Font Size Ladder (`w:sz` half-pt) | Ink & Accent Palette | Tables & Embedded Media | Target Word Budget & Page Fit |
|---|---|---|---|---|---|---|
| **`initial_cover_letter`** | A4 Portrait (`11906 × 16838 dxa`) · T/B `72.0 pt` (`1440`), L/R `90.0 pt` (`1800`) *(options: `--paper letter`, `--paper letter_compact`)* | `Times New Roman` (`ascii`, `hAnsi`, `cs`, `eastAsia`) | **`11.0 pt` (`22`)** uniform across all roles | `#000000` only (*Italic* for journal names, species, stats; **Bold** on signature name and optional title/referee heading) | `0` tables, `0` images | **Target `320–430` words** (audit pass `250–460w`), **strictly 1 page** |
| **`revision_cover_letter`** | A4 Portrait (`11906 × 16838 dxa`) · T/B `72.0 pt` (`1440`), L/R `90.0 pt` (`1800`) *(option: `--paper letter`)* | `Times New Roman` (`ascii`, `hAnsi`, `cs`, `eastAsia`) | **`12.0 pt` (`24`)** uniform across all roles | `#000000` only (**Bold** on Manuscript ID/Title banner, numbered item anchors, signature name; *Italic* on journal names) | `0` tables, `0` images | **Tier 1:** `150–220w` (`120–250w` pass, 1 p) · **Tier 2:** `260–380w` (`220–450w` pass, 1 p target) · **Tier 3:** `280–450w` (1–1.5 p) |
| **`response_to_reviewers`** | A4 Portrait (`11906 × 16838 dxa`) · T/B `72.0 pt` (`1440`), L/R `90.0 pt` (`1800`) *(option: `--paper letter`)* | `Times New Roman` (`ascii`, `hAnsi`, `cs`, `eastAsia`) | **3-step `1.5 pt` ladder:** `12.0 pt` (`24`) title/major headings · `10.5 pt` (`21`) metadata/comments/responses/captions · `9.0 pt` (`18`) quotes/tables/notes | `#000000` Bold comments & headings · **`#002FFE`** (`modern` default) or **`#0070C0`** (`classic`) Bold `Response:` / Regular reply prose / Italic quotes | Strict three-line tables (`1.0 pt` / `0.75 pt`, zero vertical/body rules, white fill) · Inline PNG/JPG `w:drawing` aspect-locked `<= 14.0 cm` | Adaptive by review scope (`>= 80w`; Level A / B / C depth) |

---

## 2. Unit Conversion Constants (Normative)

Use exact integer rounding for all OOXML attributes emitted by `build_correspondence_docx.py` and verified by `audit_correspondence.py`:

| OOXML Unit | Exact Conversion Formula | Canonical Reference Values |
|---|---|---|
| **Twips (`dxa`)** | `dxa = round(pt * 20)` = `round(cm * 566.929134)` = `round(in * 1440)` | `1.0 pt = 20`; `6.0 pt = 120`; `9.0 pt = 180`; `18.0 pt = 360`; `1.0 in (2.54 cm, 72.0 pt) = 1440`; `1.25 in (3.175 cm, 90.0 pt) = 1800` |
| **Half-Points (`w:sz`, `w:szCs`)** | `half_pt = round(pt * 2)` | `9.0 pt = "18"`; `10.5 pt = "21"`; `11.0 pt = "22"`; `12.0 pt = "24"` |
| **Line Spacing (`w:line`, `w:lineRule="auto"`)** | `line = round(multiplier * 240)` | `1.00× = "240"`; `1.05× = "252"`; `1.10× = "264"`; `1.15× = "276"` |
| **Border Width (`w:sz` in borders)** | `eighths_pt = round(pt * 8)` | `1.0 pt = "8"`; `0.75 pt = "6"`; `0 pt = "0"` (`w:val="none"`) |
| **EMUs (`wp:extent`, `a:ext`)** | `1 in = 914,400`; `1 cm = 360,000`; `1 pt = 12,700`; `1 dxa = 635` | `14.0 cm = 5,040,000`; `18.5 cm = 6,660,000`; A4 text width `8306 dxa = 5,274,310`; Letter text width `8640 dxa = 5,486,400` |

---

## 3. Page Setup, Paper Profiles & Header/Footer Rules

### 3.1 Paper Profiles (`w:sectPr`)

| Profile (`--paper`) | Orientation | Page Size (`pt` / `cm` / `dxa`) | Top / Bottom Margin | Left / Right Margin | Header / Footer Dist | Printable Width | Printable Height |
|---|---|---|---|---|---|---|---|
| **`a4` (Default, All 3 Modes)** | Portrait | `595.3 × 841.9 pt` / `21.0 × 29.7 cm` / `11906 × 16838 dxa` | `72.0 pt` (`2.54 cm`, `1440 dxa`) | `90.0 pt` (`3.175 cm`, `1800 dxa`) | `36.0 pt` (`1.27 cm`, `720 dxa`) | `415.3 pt` (`14.65 cm`, `8306 dxa`, `5,274,310 EMU`) | `697.9 pt` (`24.62 cm`, `13958 dxa`, `8,863,330 EMU`) |
| **`letter` (US Journals)** | Portrait | `612.0 × 792.0 pt` / `21.59 × 27.94 cm` / `12240 × 15840 dxa` | `72.0 pt` (`2.54 cm`, `1440 dxa`) | `90.0 pt` (`3.175 cm`, `1800 dxa`) | `36.0 pt` (`1.27 cm`, `720 dxa`) | `432.0 pt` (`15.24 cm`, `8640 dxa`, `5,486,400 EMU`) | `648.0 pt` (`22.86 cm`, `12960 dxa`, `8,229,600 EMU`) |
| **`letter_compact` (`initial_cover_letter` dense 1-page option)** | Portrait | `612.0 × 792.0 pt` / `21.59 × 27.94 cm` / `12240 × 15840 dxa` | `65.2 pt` (`2.30 cm`, `1304 dxa`) | `90.0 pt` (`3.175 cm`, `1800 dxa`) | `36.0 pt` (`1.27 cm`, `720 dxa`) | `432.0 pt` (`15.24 cm`, `8640 dxa`, `5,486,400 EMU`) | `661.6 pt` (`23.34 cm`, `13232 dxa`, `8,402,320 EMU`) |

- **Gutter**: Always `0 dxa`.
- **Audit Tolerance Bands (`PAGE-01`, `PAGE-02`)**:
  - Paper dimensions must match portrait A4 (`11906 × 16838 ± 40 dxa`) or portrait Letter (`12240 × 15840 ± 40 dxa`); landscape or non-standard page sizes trigger `FAIL`. Using Letter in `revision_cover_letter` or `response_to_reviewers` emits `WARN` (A4 preferred).
  - Margin hard bounds: `< 1080 dxa` (`54.0 pt`, `1.90 cm`) or `> 2160 dxa` (`108.0 pt`, `3.81 cm`) triggers `FAIL`.
  - Clean pass band (zero warnings): Top/Bottom `1260–1500 dxa` (`63.0–75.0 pt`) and Left/Right `1380–1860 dxa` (`69.0–93.0 pt`). This clean band accommodates both the default `72/90 pt` frame and approved compact fallbacks (e.g., `72.0 pt` all around for dense Initial Cover Letters, or `70.9 pt` / `2.50 cm` all around when a Response contains wide multi-column tables).

### 3.2 Header & Footer Policy

- **Default Across All 3 Modes**: Both header and footer are **completely empty** (`0` header paragraphs, `0` footer paragraphs, no page number on 1-page cover letters).
- **Multi-Page Exception**:
  - For long `response_to_reviewers` files (`> 6–8` pages) or a rare `Tier 3` Revision Cover Letter that flows onto Page 2, an optional quiet plain page number (`9.5–10.0 pt`, `Times New Roman`, `#000000`, right-aligned or centered in the footer) is permitted.
  - Institutional letterhead graphics in the header of an Initial Cover Letter are permitted **only** when the user explicitly supplies official institutional assets.

---

## 4. Font Lock, Color Themes & Package Hygiene Invariants

### 4.1 100% `Times New Roman` Font Lock

- Set **all four** `<w:rFonts>` attributes explicitly to `Times New Roman` in BOTH `word/styles.xml` (`w:docDefaults/w:rPrDefault/w:rPr/w:rFonts` and the `Normal` style) AND every emitted `<w:rPr>`:
  ```xml
  <w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman" w:eastAsia="Times New Roman"/>
  ```
- Purge legacy fallback fonts (`MS Mincho`, `SimSun`, `Microsoft YaHei`, `Calibri`, `Cambria`, `Arial`, `DengXian`) and stray bidi language tags (e.g., `he-IL`) from `styles.xml`.
- **Hard Rule (`FONT-01`)**: Any non-empty visible `<w:r>` outside native `<m:oMath>` equations using a font other than `Times New Roman` is a `FAIL`.

### 4.2 Approved Hex Color Palette

| Token | Hex Value | Permitted Modes | Semantic Assignment |
|---|---|---|---|
| **Black (`black`)** | `#000000` | All 3 modes | **Cover Letters (100% monochrome):** every run in Initial and Revision Cover Letters. **Responses:** Document title, subtitle, opening cover note, section/subgroup headings, **verbatim reviewer comments (Bold)**, table captions/headers/cells/notes, figure captions, and closing lines. |
| **Modern Royal Blue (`modern`, Default)** | `#002FFE` | `response_to_reviewers` only | Default `--blue-theme modern` author ink: **`Response: ` label (Bold)**, **author reply prose & bullets (Regular)**, **quotation location label (Bold)**, and **verbatim manuscript/SI quotation blocks (9.0 pt Italic)**. |
| **Classic Office Blue (`classic`, Option)** | `#0070C0` | `response_to_reviewers` only | Optional `--blue-theme classic` author ink matching the user's earlier classic response palette; follows the exact same Bold / Regular / Italic semantic contract as `#002FFE`. |
| **Pure White (`white`)** | `#FFFFFF` / `none` | All 3 modes | Document background and all table cells (`w:shd` omitted or clear). |

**Color & Emphasis Hard Prohibitions (`COLOR-01`, `HL-01`, `SHD-01`)**:
1. **Single Blue Theme Lock**: Never mix `#002FFE` and `#0070C0` in the same file (`FAIL`).
2. **Banned Hue Leaks**: `#0000FF` (raw Word/hyperlink blue), red ink (`#FF0000`, reserved strictly for tracked/marked manuscripts, not clean responses), gray body text, and blue hyperlinks are prohibited (`FAIL`). Render author emails in plain `#000000` non-underlined text.
3. **Zero Highlights**: `<w:highlight>` (including `yellow`, `cyan`, `green`, and redundant `w:val="none"` cleanup clutter) MUST NOT be emitted (`HL-01` = `FAIL` on any non-`none` highlight).
4. **Zero Paragraph or Cell Shading**: `<w:pPr>/<w:shd>` and `<w:tcPr>/<w:shd>` fills (including `#EFEFEF` pasted from web submission portals) are banned (`SHD-01` / `TBL-03` = `FAIL`).

### 4.3 Package-Level OOXML Invariants

Every generated `.docx` MUST satisfy all 8 invariants:
- `track_revisions = false` (`<w:trackRevisions/>` absent in `word/settings.xml`, `XML-02`).
- `allow_ins_del = false` (`0` `<w:ins>` and `0` `<w:del>` nodes, `XML-02`).
- `allow_comments_xml = false` (`word/comments.xml` absent; `0` `<w:commentRangeStart>` / `<w:commentReference>`, `XML-03`).
- `allow_highlights = false` (`0` `<w:highlight>` nodes, `HL-01`).
- `allow_paragraph_shading = false` and `allow_table_cell_shading = false` (`SHD-01`, `TBL-03`).
- `0` empty spacer `<w:p/>` paragraphs (`BLANK-01` / `BLANK-02`); all vertical spacing uses native `<w:spacing w:before="..." w:after="..." w:line="..." w:lineRule="auto"/>`.
- `<w:widowControl/>` enabled globally; `<w:defaultTabStop w:val="720"/>` (`36.0 pt` / `0.5 in`).
- New major sections in combined `response_to_reviewers` files start with `<w:pageBreakBefore/>` on the `section_heading` paragraph rather than inserting a standalone empty page-break paragraph.

---

## 5. Exact Per-Role Typography, Spacing, Indentation & Alignment Tables

### 5.1 Mode 1: `initial_cover_letter` (`11.0 pt` Uniform Monochrome)

| Role Key (`build_correspondence_docx.py`) | Font Size (`pt` / `sz`) | Color & Weight | `w:jc` | Spacing `before / after` (`pt` \| `dxa`) | Line Spacing (`mult` \| `w:line`) | Indents `left / right / first / hang` (`pt` \| `dxa`) | Flow (`keepNext`) |
|---|---|---|---|---|---|---|---|
| `date_line` | `11.0 pt` (`22`) | `#000000` Regular | `left` | `0.0 / 6.0 pt` (`0 / 120`) | `1.15×` (`276`) | `0 / 0 / 0 / 0` | `false` |
| `recipient_line` | `11.0 pt` (`22`) | `#000000` Regular | `left` | `0.0 / 1.0 pt` (`0 / 20`) | `1.10×` (`264`) | `0 / 0 / 0 / 0` | `true` |
| `recipient_last_line` (*Journal Name*) | `11.0 pt` (`22`) | `#000000` *Italic* | `left` | `0.0 / 8.0 pt` (`0 / 160`) | `1.10×` (`264`) | `0 / 0 / 0 / 0` | `true` |
| `salutation` | `11.0 pt` (`22`) | `#000000` Regular | `left` | `0.0 / 6.0 pt` (`0 / 120`) | `1.15×` (`276`) | `0 / 0 / 0 / 0` | `true` |
| `body_paragraph` | `11.0 pt` (`22`) | `#000000` Regular (*Journal* Italic) | `both` | `0.0 / 6.0 pt` (`0 / 120`) | `1.15×` (`276`) | `0 / 0 / 0 / 0` | `false` |
| `declaration_paragraph` | `11.0 pt` (`22`) | `#000000` Regular | `both` | `0.0 / 6.0 pt` (`0 / 120`) | `1.15×` (`276`) | `0 / 0 / 0 / 0` | `false` |
| `closing_line` (`Sincerely,`) | `11.0 pt` (`22`) | `#000000` Regular | `left` | `4.0 / 5.0 pt` (`80 / 100`) | `1.15×` (`276`) | `0 / 0 / 0 / 0` | `true` |
| `signature_name` | `11.0 pt` (`22`) | `#000000` **Bold** | `left` | `0.0 / 1.0 pt` (`0 / 20`) | `1.10×` (`264`) | `0 / 0 / 0 / 0` | `true` |
| `signature_line` | `11.0 pt` (`22`) | `#000000` Regular | `left` | `0.0 / 1.0 pt` (`0 / 20`) | `1.10×` (`264`) | `0 / 0 / 0 / 0` | `false` (`true` on non-final lines) |

### 5.2 Mode 2: `revision_cover_letter` (`12.0 pt` Uniform Monochrome)

| Role Key (`build_correspondence_docx.py`) | Font Size (`pt` / `sz`) | Color & Weight | `w:jc` | Spacing `before / after` (`pt` \| `dxa`) | Line Spacing (`mult` \| `w:line`) | Indents `left / right / first / hang` (`pt` \| `dxa`) | Flow (`keepNext`) |
|---|---|---|---|---|---|---|---|
| `manuscript_banner` (`Re: Revision of Manuscript [ID]`) | `12.0 pt` (`24`) | `#000000` **Bold** | `left` | `0.0 / 3.0 pt` (`0 / 60`) | `1.15×` (`276`) | `0 / 0 / 0 / 0` | `true` |
| `manuscript_title_banner` (Title line) | `12.0 pt` (`24`) | `#000000` **Bold** | `left` | `0.0 / 9.0 pt` (`0 / 180`) | `1.15×` (`276`) | `0 / 0 / 0 / 0` | `true` |
| `date_line` *(optional; standard in Tier 3)* | `12.0 pt` (`24`) | `#000000` Regular | `left` | `0.0 / 7.0 pt` (`0 / 140`) | `1.15×` (`276`) | `0 / 0 / 0 / 0` | `false` |
| `salutation` | `12.0 pt` (`24`) | `#000000` Regular | `left` | `0.0 / 7.0 pt` (`0 / 140`) | `1.15×` (`276`) | `0 / 0 / 0 / 0` | `true` |
| `body_paragraph` | `12.0 pt` (`24`) | `#000000` Regular (*Journal* Italic) | `both` | `0.0 / 7.0 pt` (`0 / 140`) | `1.15×` (`276`) | `0 / 0 / 0 / 0` | `false` |
| `change_list_item` *(Tier 2 & Tier 3 numbered items)* | `12.0 pt` (`24`) | `#000000` Regular (**Bold** anchor) | `both` | `0.0 / 5.0 pt` (`0 / 100`) | `1.15×` (`276`) | `18.0 / 0 / 0 / 18.0 pt` (`360 / 0 / 0 / 360`) | `false` |
| `file_manifest_paragraph` | `12.0 pt` (`24`) | `#000000` Regular | `both` | `0.0 / 7.0 pt` (`0 / 140`) | `1.15×` (`276`) | `0 / 0 / 0 / 0` | `false` |
| `closing_line` (`Yours sincerely,`) | `12.0 pt` (`24`) | `#000000` Regular | `left` | `5.0 / 5.0 pt` (`100 / 100`) | `1.15×` (`276`) | `0 / 0 / 0 / 0` | `true` |
| `signature_name` | `12.0 pt` (`24`) | `#000000` **Bold** | `left` | `0.0 / 1.0 pt` (`0 / 20`) | `1.10×` (`264`) | `0 / 0 / 0 / 0` | `true` |
| `signature_line` | `12.0 pt` (`24`) | `#000000` Regular | `left` | `0.0 / 1.0 pt` (`0 / 20`) | `1.10×` (`264`) | `0 / 0 / 0 / 0` | `false` (`true` on non-final lines) |

*(Use explicit typed numbering `1. `, `2. `, `3. ` with `left="360"` and `hanging="360"` on `change_list_item` rather than fragile OOXML `<w:numPr>` auto-numbering lists.)*

### 5.3 Mode 3: `response_to_reviewers` (`12.0 / 10.5 / 9.0 pt` Black + Primary Blue)

In this table, **`Blue`** resolves to `#002FFE` under `--blue-theme modern` (default) or `#0070C0` under `--blue-theme classic`.

| Role Key (`build_correspondence_docx.py`) | Font Size (`pt` / `sz`) | Color & Style | `w:jc` | Spacing `before / after` (`pt` \| `dxa`) | Line Spacing (`mult` \| `w:line`) | Indents `left / right / first / hang` (`pt` \| `dxa`) | Flow & Special Rules |
|---|---|---|---|---|---|---|---|
| `doc_title` | `12.0 pt` (`24`) | `#000000` **Bold** | `left` | `0.0 / 3.0 pt` (`0 / 60`) | `1.15×` (`276`) | `0 / 0 / 0 / 0` | `keepNext=true` |
| `doc_metadata_line` (`Manuscript ID`, `Title`, `Journal`, `Revision Stage`) | `10.5 pt` (`21`) | `#000000` **Bold** label + Regular value (*Journal* Italic) | `left` | `0.0 / 2.0 pt` (`0.0 / 8.0 pt` on final line) | `1.15×` (`276`) | `0 / 0 / 0 / 0` | `keepNext=true` |
| `cover_note_paragraph` | `10.5 pt` (`21`) | `#000000` Regular | `both` | `0.0 / 6.0 pt` (`0 / 120`) | `1.15×` (`276`) | `0 / 0 / 0 / 0` | `widowControl=true` |
| `section_heading` (`Summary of Major Changes`, `Response to Editor`, `Response to Reviewer #N`) | `12.0 pt` (`24`) | `#000000` **Bold** | `left` | `12.0 / 6.0 pt` (`240 / 120`) | `1.15×` (`276`) | `0 / 0 / 0 / 0` | `keepNext=true`; `<w:pageBreakBefore/>` when `page_break_before=true` |
| `sub_heading` (`Major Comments`, `Minor Comments`) | `10.5 pt` (`21`) | `#000000` **Bold** | `left` | `8.0 / 4.0 pt` (`160 / 80`) | `1.15×` (`276`) | `0 / 0 / 0 / 0` | `keepNext=true` |
| `reviewer_comment` (100% verbatim) | `10.5 pt` (`21`) | `#000000` **Bold** | `both` | `9.0 / 4.0 pt` (`180 / 80`) | `1.15×` (`276`) | `0 / 0 / 0 / 0` | `keepNext=true` on **final** paragraph only (never `keepLines=true` on multi-line comments) |
| `response_lead` (first reply paragraph) | `10.5 pt` (`21`) | **`Blue`** Regular + **`Blue` Bold** `Response: ` prefix | `both` | `0.0 / 5.0 pt` (`0 / 100`) | `1.15×` (`276`) | `0 / 0 / 0 / 0` | Inline prefix prevents orphaned `Response:` labels |
| `response_body` (subsequent reply paragraphs) | `10.5 pt` (`21`) | **`Blue`** Regular | `both` | `0.0 / 5.0 pt` (`0 / 100`) | `1.15×` (`276`) | `0 / 0 / 0 / 0` | `widowControl=true` |
| `response_bullet` | `10.5 pt` (`21`) | **`Blue`** Regular | `both` | `0.0 / 4.0 pt` (`0 / 80`) | `1.15×` (`276`) | `18.0 / 0 / 0 / 12.0 pt` (`360 / 0 / 0 / 240`) | Explicit bullet/number prefix |
| `quote_location_label` (`Revised manuscript, Lines X–Y:`) | `10.5 pt` (`21`) | **`Blue`** **Bold** | `left` | `3.0 / 2.0 pt` (`60 / 40`) | `1.15×` (`276`) | `0 / 0 / 0 / 0` | `keepNext=true` (binds label to quote) |
| `verbatim_quote` (exact manuscript/SI excerpt) | `9.0 pt` (`18`) | **`Blue`** *Italic* | `both` | `0.0 / 5.0 pt` (`0 / 100`) | `1.10×` (`264`) | `18.0 / 9.0 / 0 / 0 pt` (`360 / 180 / 0 / 0`) | Typographic quotes `“...”`; never `< 9.0 pt` |
| `table_caption` (above table) | `10.5 pt` (`21`) | `#000000` **Bold** label + Regular title | `left` | `6.0 / 3.0 pt` (`120 / 60`) | `1.10×` (`264`) | `0 / 0 / 0 / 0` | `keepNext=true` (binds caption to table) |
| `table_header_cell` | `9.0 pt` (`18`) | `#000000` **Bold** | `left` *(or `col_align`)* | `1.0 / 1.0 pt` (`20 / 20`) | `1.05×` (`252`) | `0 / 0 / 0 / 0` | Inside `<w:tblHeader/>` row |
| `table_body_cell` | `9.0 pt` (`18`) | `#000000` Regular | `left` *(or `col_align`)* | `1.0 / 1.0 pt` (`20 / 20`) | `1.05×` (`252`) | `0 / 0 / 0 / 0` | Inside `<w:cantSplit/>` row |
| `table_note` (below table) | `9.0 pt` (`18`) | `#000000` Regular | `left` | `2.0 / 6.0 pt` (`40 / 120`) | `1.05×` (`252`) | `0 / 0 / 0 / 0` | `widowControl=true` |
| `figure_paragraph` | `10.5 pt` (`21`) | Inline `<w:drawing>` | `center` *(or `left`)* | `6.0 / 3.0 pt` (`120 / 60`) | `1.00×` (`240`) | `0 / 0 / 0 / 0` | `keepNext=true` (binds figure to caption) |
| `figure_caption` (below figure) | `10.5 pt` (`21`) | `#000000` **Bold** label + Regular text | `both` | `0.0 / 7.0 pt` (`0 / 140`) | `1.10×` (`264`) | `0 / 0 / 0 / 0` | `widowControl=true` |
| `closing_line` | `10.5 pt` (`21`) | `#000000` Regular | `left` | `8.0 / 3.0 pt` (`160 / 60`) | `1.15×` (`276`) | `0 / 0 / 0 / 0` | Standard |

### 5.4 Inline Markup Parsing Contract

Prose fields in JSON payloads support five minimal inline tokens parsed into adjacent `<w:r>` runs that inherit the parent role's font, size, and color:
- `**text**` -> toggles `<w:b/>` ON (e.g., bold lead-in labels).
- `*text*` -> toggles `<w:i/>` ON (e.g., journal names, scientific binomials, statistical symbols *p*, *R*).
- `***text***` -> toggles both `<w:b/>` and `<w:i/>` ON.
- `^{text}` -> `<w:vertAlign w:val="superscript"/>` (e.g., `g C m^{-2} yr^{-1}`, `R^{2}`).
- `_{text}` -> `<w:vertAlign w:val="subscript"/>` (e.g., `CO_{2}`, `NO_{3}^{-}`). Bare `_` without braces is emitted as literal text so accidental underscore variable identifiers remain detectable by `HYG-02`.

---

## 6. Three-Line Table Border & Layout Specification

All tables in `response_to_reviewers` (including `Summary of Major Changes` and embedded analytical/sensitivity tables) MUST strictly follow the academic three-line table architecture:

### 6.1 Exact OOXML Border Rules (Word + WPS + LibreOffice Precedence Safe)

| Target Element | `top` | `bottom` | `left` | `right` | `insideH` | `insideV` |
|---|---|---|---|---|---|---|
| **Table Level (`<w:tblBorders>`)** | `single`, `sz="8"` (`1.0 pt`), `#000000` | `single`, `sz="8"` (`1.0 pt`), `#000000` | `none` (`sz="0"`) | `none` (`sz="0"`) | `none` (`sz="0"`) | `none` (`sz="0"`) |
| **Row 0 Header Cells (`<w:tcBorders>`)** | `single`, `sz="8"` (`1.0 pt`), `#000000` | `single`, `sz="6"` (`0.75 pt`), `#000000` | `none` (`sz="0"`) | `none` (`sz="0"`) |: |: |
| **Middle Body Rows `1..N-2` (`<w:tcBorders>`)** | *(omit)* | *(omit)* | `none` (`sz="0"`) | `none` (`sz="0"`) |: |: |
| **Final Body Row `N-1` (`N >= 2`) (`<w:tcBorders>`)** | *(omit)* | `single`, `sz="8"` (`1.0 pt`), `#000000` | `none` (`sz="0"`) | `none` (`sz="0"`) |: |: |

**Why Middle/Last Row `top` Is Omitted**: Omitting `top` on Rows `1..N-1` ensures Word, LibreOffice, and WPS NEVER overwrite Row 0's `0.75 pt` bottom divider with a cell-level `none`/`nil` top rule, even in 2-row tables.

### 6.2 Table Geometry, Cell Margins & Row Behavior

- **Table Layout**: `<w:tblLayout w:type="fixed"/>` with total width equal to `content_width_dxa` (`8306 dxa` on A4, `8640 dxa` on Letter).
- **Column Widths**: Normalize `col_widths_pct` (or proportional weights) so `sum(col_widths_dxa) == content_width_dxa` exactly; write identical widths to both `<w:tblGrid><w:gridCol w:w="..."/></w:tblGrid>` and every `<w:tcW w:w="..." w:type="dxa"/>`.
- **Cell Margins (`w:tblCellMar`)**: Top `60 dxa` (`3.0 pt`), Bottom `60 dxa` (`3.0 pt`), Left `100 dxa` (`5.0 pt`), Right `100 dxa` (`5.0 pt`).
- **Vertical Alignment**: `<w:vAlign w:val="center"/>`.
- **Background Shading**: Pure white / transparent (`w:shd` omitted; zero gray headers, zero zebra striping; `TBL-03`).
- **Pagination**: Set `<w:tblHeader/>` on Row 0 (automatic header repetition across page breaks) and `<w:cantSplit/>` on every `<w:trPr>`.
- **Typography**: `9.0 pt` (`sz="18"`) `Times New Roman` `#000000`; Bold in Row 0, Regular in Rows `1..N-1`; left-align text columns and right- or center-align numeric columns.

---

## 7. Inline Image Embedding Specification (`w:drawing`)

Responses may embed approved revised manuscript figures or diagnostic plots directly below the relevant comment so reviewers inspect changes without switching files:

1. **Supported Formats**: `.png` and `.jpg`/`.jpeg` only (high-resolution exports `>= 300 DPI`; never embed legacy VML `<w:pict>`).
2. **Pure-Stdlib Pixel Dimension Decoding** (no external imaging libraries required):
   - **PNG** (signature `\x89PNG\r\n\x1a\n`): read `width_px, height_px = struct.unpack(">II", data[16:24])` from the `IHDR` chunk.
   - **JPEG** (signature `\xff\xd8`): scan `0xFF <marker>` segments until an SOF marker in `{0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF}`, then read `height_px, width_px = struct.unpack(">HH", segment[3:7])`.
3. **Aspect-Ratio-Locked EMU Calculation**:
   - `max_w_emu = min(round(width_cm * 360000), content_width_emu)`: default `width_cm = 14.0` (`5,040,000 EMU`), hard-capped at `content_width_emu` (`5,274,310 EMU` on A4; `5,486,400 EMU` on Letter).
   - `max_h_emu = round(max_height_cm * 360000)`: default `max_height_cm = 18.5` (`6,660,000 EMU`).
   - Compute `cx = max_w_emu` and `cy = round(cx * (height_px / width_px))`. If `cy > max_h_emu`, scale proportionally: `scale = max_h_emu / cy; cx = round(cx * scale); cy = max_h_emu`.
   - Enforce `<a:graphicFrameLocks noChangeAspect="1"/>` and matching `<wp:extent cx="{cx}" cy="{cy}"/>` + `<a:ext cx="{cx}" cy="{cy}"/>`.
   - Tolerance: `| (cx / cy) / (width_px / height_px) - 1.0 | <= 0.002` at generation (`<= 0.02` audit pass gate `IMG-01`).
4. **OOXML Package Plumbing**:
   - Store image binary at `word/media/image{k}.{ext}`.
   - Register `<Default Extension="png" ContentType="image/png"/>` and/or `jpg`/`jpeg` (`image/jpeg`) in `[Content_Types].xml`.
   - Register `<Relationship Id="rId{n}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="media/image{k}.{ext}"/>` in `word/_rels/document.xml.rels`.
   - Assign strictly unique monotonically increasing positive integer IDs to `<wp:docPr id="..." name="Picture {k}" descr="..."/>` and `<pic:cNvPr id="..." name="image{k}.{ext}"/>`.
5. **Caption Cohesion**: Center the image paragraph (`w:jc="center"`) with `<w:keepNext/>` enabled so the graphic never separates from its `figure_caption` immediately below.

---

## 8. Legacy Defect Classes Eliminated by the V1.0 Standard

Direct OOXML diagnostics on typical real-world correspondence files routinely surface recurring formatting artifacts introduced by manual copy-pasting across Word, WPS, and journal portals. V1.0 locks clean habits and eliminates each legacy defect class systematically:

| Layout / OOXML Dimension | Recurring Legacy Defect Pattern | V1.0 Reconciled Standard & Engineering Rationale |
|---|---|---|
| **Paper Size & Margins** | Mixed US Letter and A4 across letters and responses; uneven margins across drafts. | **Lock A4 Portrait, `72/72/90/90 pt` (`1440/1800 dxa`)** across all 3 modes for unified international geometry; keep `--paper letter` & `--paper letter_compact` for US journals. |
| **Header / Footer** | Inconsistent header/footer distances left from older templates. | **Standardize `36.0 / 36.0 pt` (`720 dxa`), empty by default**; permit subtle footer page numbers only on multi-page Responses or rare 2-page Tier 3 letters. |
| **Font Purity** | Stray CJK/fallback fonts (`SimSun`, `Microsoft YaHei`, `MS Mincho`, `Calibri`) inherited from `docDefaults` or pasted runs. | **Lock `Times New Roman` across all 4 slots** (`ascii`, `hAnsi`, `cs`, `eastAsia`) in `docDefaults`, `Normal`, and every run (`FONT-01` / `FONT-02` = `FAIL`). |
| **Font Size Ladder** | Stray paste-size drift (`7.5 pt` collapsed text or `13.5 pt` pasted fragments) alongside inconsistent body/quote sizes. | **Mode-calibrated ladders:** `11.0 pt` (Initial CL), `12.0 pt` (Revision CL), **`12.0 / 10.5 / 9.0 pt`** (Response). Eliminates illegible collapse and paste-size drift (`SIZE-01`). |
| **Ink Palette & `Response:` Color** | Residual yellow template highlights, `#EFEFEF` web-portal paragraph shading, mixed blue hues (`#002FFE` + `#0000FF`), or black `Response:` labels blending into comments. | **Cover letters pure `#000000`. Responses `#000000` + one locked Primary Blue (`#002FFE` default, `#0070C0` classic).** Style `Response: ` inline in **Primary Blue Bold** for clear visual separation; ban `#0000FF`, all highlights (`HL-01`), and all shading (`SHD-01`). |
| **Vertical Spacing & Blank Enters** | Zero paragraph spacing paired with stacks of manual empty Enter paragraphs (`2x–4x` blank chains). | **Zero blank spacer paragraphs (`0`).** Enforce explicit `w:before` / `w:after` twips and `1.15×` (`276`) body line spacing; use `<w:pageBreakBefore/>` on new reviewer sections (`BLANK-01`/`BLANK-02`). |
| **Alignment & Indentation** | Mixed first-line indents on salutations/signatures, accidental left-aligned body paragraphs, or inconsistent quote indents. | **Universal `0.0 pt` first-line indent** for prose; `jc="both"` on multi-line prose/comments/quotes; `jc="left"` on dates, headers, salutations, headings, captions, signatures; clean block indent `18 / 9 pt` on verbatim quotes and `18 pt` hanging indent on numbered revision items. |
| **Tables** | Full box grids, mismatched border weights (`0.5 pt` / `1.5 pt`), or gray shaded headers pasted from spreadsheets. | **Unified three-line standard (`TBL-01`–`TBL-04`):** `1.0 pt` (`sz="8"`) outer top/bottom, `0.75 pt` (`sz="6"`) header divider, zero vertical or body horizontal borders, pure white fill, `9.0 pt` TNR, `<w:tblHeader/>`, `<w:cantSplit/>`. |
| **Media, Comments & Revisions** | Legacy VML `w:pict` drawings, leftover template Word comments, or unresolved tracked changes. | **Clean DrawingML `<w:drawing><wp:inline>` only** (`IMG-01`); zero legacy VML, zero comments (`XML-03`), zero tracked changes (`XML-02`), zero unresolved template blanks (`HYG-03`). |

---

## 9. Deterministic OOXML Audit Rules Summary (`audit_correspondence.py`)

`audit_correspondence.py` verifies every generated or manually edited correspondence file against these machine-checkable gates:

| Rule ID | Scope | Severity | Exact Verification Check |
|---|---|---|---|
| `XML-01` | All 3 (`.docx`) | **FAIL** | All 6 core OOXML parts (`[Content_Types].xml`, `_rels/.rels`, `word/document.xml`, `word/styles.xml`, `word/settings.xml`, `word/_rels/document.xml.rels`) present and well-formed. |
| `XML-02` | All 3 (`.docx`) | **FAIL** | Track changes OFF (`<w:trackRevisions>` absent) and `0` `<w:ins>` / `<w:del>` nodes. |
| `XML-03` | All 3 (`.docx`) | **FAIL** | `word/comments.xml` absent and `0` comment range/reference nodes. |
| `FONT-01` / `FONT-02` | All 3 (`.docx`) | **FAIL** / **WARN** | `FONT-01`: 100% of visible non-equation runs use `Times New Roman`. `FONT-02`: all 4 `docDefaults` font slots locked to `Times New Roman`. |
| `HL-01` | All 3 (`.docx`) | **FAIL** | `0` colored `<w:highlight>` elements anywhere (including whitespace runs). |
| `SHD-01` | All 3 (`.docx`) | **FAIL** | `0` non-white `<w:pPr>/<w:shd>` paragraph fills (catches `#EFEFEF`). |
| `BLANK-01` / `BLANK-02` | All 3 (`.docx`) | **FAIL** / **WARN** | `BLANK-01`: `0` consecutive (`>= 2`) empty `<w:p>` chains. `BLANK-02`: flags `>= 3` standalone empty spacers in cover letters or `> 10%` empty paragraphs in responses. |
| `PAGE-01` / `PAGE-02` | All 3 (`.docx`) | **FAIL** / **WARN** | Portrait A4/Letter geometry (`PAGE-01`); margins within hard bounds `54–108 pt` and clean pass band `63–75 pt` T/B, `69–93 pt` L/R (`PAGE-02`). |
| `SIZE-01` | All 3 (`.docx`) | **FAIL** / **WARN** | Rejects `< 8.5 pt` (`< 17` half-pt) or `> 14.0 pt` (`> 28`); verifies mode-specific size bands (`11 pt`, `12 pt`, or `{9.0, 9.5, 10.0, 10.5, 12.0} pt`). |
| `COLOR-01` / `COLOR-02` | All 3 (`.docx`) | **FAIL** / **WARN** | Cover letters `#000000` only; responses `#000000` + exactly one locked blue theme (`#002FFE` XOR `#0070C0`), zero `#0000FF`/red; verifies both Black Bold comments and Primary Blue responses exist (`COLOR-02`). |
| `TBL-01`–`TBL-04` | All 3 (if tables) | **FAIL** / **WARN** | `0` vertical rules (`TBL-01`), `0` internal body horizontal rules (`TBL-02`), `0` cell shading (`TBL-03`), exact `1.0 pt` outer + `0.75 pt` header divider (`TBL-04`). |
| `IMG-01` | All 3 (if images) | **FAIL** / **WARN** | Valid `r:embed` target in `word/media/*`, unique `wp:docPr` IDs, `cx <= content_width_emu`, PNG/JPG aspect ratio error `<= 2%`; warns on legacy `<w:pict>`. |
| `BUDGET-01` / `STRUCT-01` | All 3 | **FAIL** / **WARN** | Mode word-count bands (`BUDGET-01`) and mandatory structural slots + zero dangling `attached below` pointers (`STRUCT-01`). |
| `STANCE-01`–`STANCE-05` | All 3 (Author prose only) | **FAIL** / **WARN** | Zero apologies (`STANCE-01`), zero flattery spam (`STANCE-02`), zero AI hype/stacked hedges (`STANCE-03`), zero time/funding excuses (`STANCE-04`), zero hostile rebukes or hollow one-line replies (`STANCE-05`). |
| `ISO-01` | Response (`--isolated-reviewer`) | **FAIL** | Zero cross-reviewer leakage in standalone per-reviewer response files. |
| `HYG-01`–`HYG-04` & `PRIV-01` | All 3 | **FAIL** / **WARN** | Zero contractions (`HYG-01`), zero internal codes/underscore variables (`HYG-02`), zero unresolved placeholders (`HYG-03`), zero CJK/full-width leaks & clean en dashes (`HYG-04`), zero local filesystem paths (`PRIV-01`). |
