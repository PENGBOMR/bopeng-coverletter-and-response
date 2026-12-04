# `bopeng-coverletter-and-response` (V1.0)

**Submission-Grade Academic Cover Letters & Evidence-Rich Blue-Black Word Responses to Reviewers**  
**学术期刊初投信、返修信与蓝黑证据型 Word 审稿回复信旗舰 Skill（含零依赖 OOXML 生成器与双模审计脚本）**

`bopeng-coverletter-and-response` is a standalone Antigravity & Codex skill for drafting, structuring, generating, and auditing academic journal correspondence across the full submission lifecycle:

1. **Initial Submission Cover Letter (`initial_cover_letter`)**: Strict 1-page, 6-part submission letter (`320–430` words) calibrated for Elsevier, Wiley, Springer, AGU, and Nature Portfolio, anchored in verified quantitative findings and truth-preserving declarations.
2. **Revision Cover Letter (`revision_cover_letter`)**: Three-tier editorial transmittal engine covering **Tier 1** concise minor revisions (`150–220` words), **Tier 2** substantive major revisions (`260–380` words with bold-anchored numbered upgrades and verified file-bundle confirmation), and **Tier 3** resubmissions after rejection (`3A`), journal transfers/cascades (`3B`), and evidence-based editorial appeals (`3C`) (`280–450` words, `1–1.5` pages).
3. **Point-by-Point Response to Reviewers (`response_to_reviewers`)**: Evidence-rich, calibrated black/blue Word responses supporting both **Isolated Per-Reviewer** standalone files (strict mutual reviewer blindness) and **Combined Single Word Files** (optional `Summary of Major Changes` three-line table + real page breaks per reviewer).

---

## 核心风格基因与工程规范 / Authentic Style DNA & Engineering Contract

Calibrated from 8 anonymized real-world journal correspondence manuscripts and reconciled into one strict, conflict-free OOXML standard (zero third-party Python libraries required):

- **Font Purity (`Times New Roman` 100%)**: Explicitly locked across all four OOXML slots (`w:ascii`, `w:hAnsi`, `w:cs`, `w:eastAsia`) in `word/styles.xml` and every text run, eliminating stray `Calibri`, `SimSun`, `Microsoft YaHei`, or `MS Mincho` fallback glyphs.
- **High-Contrast Two-Ink Response System (蓝黑双色视觉分层)**:
  - **Pure Black (`#000000`)**: Document title, section headings (`12.0 pt` Bold), verbatim unmodified Reviewer Comments (`10.5 pt` Bold), table/figure captions (`10.5 pt`), and three-line table content (`9.0 pt`).
  - **Primary Author Blue**: Default Royal Blue **`#002FFE`** (`--blue-theme modern`) or optional Classic Office Blue **`#0070C0`** (`--blue-theme classic`, never mixed; raw `#0000FF` banned) for inline Bold **`Response: `** labels (`10.5 pt`), Regular author prose (`10.5 pt`), Bold quotation location labels (`10.5 pt`), and indented Italic verbatim manuscript quotations (`9.0 pt`, `18.0 pt` left / `9.0 pt` right indent).
- **Academic Three-Line Tables & Inline Figures (标准三线表与原比例插图)**:
  - Native OOXML three-line tables with exact **`1.0 pt` (`sz="8"`)** top/bottom outer rules, **`0.75 pt` (`sz="6"`)** header bottom divider, zero vertical rules, zero internal body rules, pure white cell fill, `<w:tblHeader/>` repeating header, and `<w:cantSplit/>` rows.
  - Pure-stdlib PNG/JPG inline image embedding (`w:drawing`) reading real pixel dimensions from file headers so native aspect ratios stay locked (`<= 14.0 cm` default width, `<= 18.5 cm` max height, bound to caption via `keepNext`).
- **Zero Formatting Residue (零脏格式残留)**: Replaces manual blank-paragraph Enter chains with real `w:before` / `w:after` twip spacing and `<w:pageBreakBefore/>`. Guarantees track changes OFF, `0` `<w:ins>`/`<w:del>`, `0` Word comments, `0` yellow highlights, and `0` pasted `#EFEFEF` portal shading.
- **Calibrated Non-Groveling Stance (不卑不亢学术定力)**: Enforces 4-tier pre-draft triage, adaptive evidence depth (Levels A/B/C), Word-verified continuous line references (`Lines X–Y` with en dash), mutual reviewer blindness (`--isolated-reviewer`), and hard bans on apologies, journal flattery, AI clichés, non-scientific time/funding excuses, contractions, and internal underscore codes.

---

## 统一版式与字数速查 / Typography & Word-Budget Contract

| Mode (`--mode`) | Default Paper & Margins | Font | Size Ladder (`w:sz`) | Ink Palette | Tables & Inline Media | Word Budget |
|---|---|---|---|---|---|---|
| `initial_cover_letter` | A4 (`11906×16838 dxa`; `--paper letter` / `letter_compact` opt.) · T/B `72 pt` (`1440`), L/R `90 pt` (`1800`) | `Times New Roman` (all 4 slots) | `11.0 pt` (`22`) uniform | `#000000` only (Bold signature name / optional title or referee heading; *Italic* journals & binomials) | `0` tables, `0` media | `320–430w` (pass `250–460w`, strictly 1 page) |
| `revision_cover_letter` | A4 (`11906×16838 dxa`; `--paper letter` opt.) · T/B `72 pt` (`1440`), L/R `90 pt` (`1800`) | `Times New Roman` (all 4 slots) | `12.0 pt` (`24`) uniform | `#000000` only (Bold Manuscript ID/Title banner, item labels, signature name; *Italic* journals) | `0` tables, `0` media | Tier 1: `120–250w` (`150–220w` target, 1 p); Tier 2: `220–450w` (`260–380w` target, 1 p); Tier 3: `280–450w` (`1–1.5` p) |
| `response_to_reviewers` | A4 (`11906×16838 dxa`; `--paper letter` opt.) · T/B `72 pt` (`1440`), L/R `90 pt` (`1800`) | `Times New Roman` (all 4 slots) | `12.0 pt` (`24`) title/section headings · `10.5 pt` (`21`) metadata/comments/responses/captions · `9.0 pt` (`18`) quotes/tables/notes | `#000000` Bold comments/headings · **`#002FFE`** (`modern`) or **`#0070C0`** (`classic`) Bold `Response:` / Regular prose / Italic quotes | Three-line: `1.0 pt` (`sz="8"`) top/bottom, `0.75 pt` (`sz="6"`) header divider, `none` vertical/body, white fill · Inline PNG/JPG `w:drawing` aspect-locked `<= 14.0 cm` | No upper cap (adaptive Level A/B/C depth; `>= 80w`) |

---

## 仓库结构 / Repository Structure

```text
bopeng-coverletter-and-response/
├── SKILL.md                                 # Skill router, 5-stage workflow, quick-reference contract
├── README.md                                # Bilingual overview, CLI guide, installation
├── LICENSE                                  # MIT License
├── .gitignore                               # Python, OS, and local Word temp-file ignores
├── .gitattributes                           # Cross-platform LF line endings & binary markers
├── agents/
│   └── openai.yaml                          # Codex / Agent UI metadata
├── references/
│   ├── typography_and_layout_spec.md        # Single source of truth for OOXML twips, hex, spacing, tables, media
│   ├── initial_cover_letter_guide.md        # 6-part initial cover letter manual & publisher adaptation matrix
│   ├── revision_cover_letter_guide.md       # 3-tier revision, resubmission, transfer, and appeal manual
│   ├── response_to_reviewers_guide.md       # 4-tier triage, adaptive depth A/B/C, line mapping, blindness manual
│   └── synthetic_exemplar_bank.md           # 100% synthetic worked letters, responses, and JSON payload templates
├── scripts/
│   ├── build_correspondence_docx.py         # Pure Python 3.10+ stdlib OOXML generator (all 3 modes)
│   └── audit_correspondence.py              # Pure Python 3.10+ stdlib OOXML + stance/hygiene/blindness auditor
└── tests/
    └── test_correspondence_skill.py         # Zero-dependency end-to-end build & defect-detection test suite
```

Direct links: [SKILL.md](./SKILL.md) · [typography_and_layout_spec.md](./references/typography_and_layout_spec.md) · [initial_cover_letter_guide.md](./references/initial_cover_letter_guide.md) · [revision_cover_letter_guide.md](./references/revision_cover_letter_guide.md) · [response_to_reviewers_guide.md](./references/response_to_reviewers_guide.md) · [synthetic_exemplar_bank.md](./references/synthetic_exemplar_bank.md) · [build_correspondence_docx.py](./scripts/build_correspondence_docx.py) · [audit_correspondence.py](./scripts/audit_correspondence.py) · [test_correspondence_skill.py](./tests/test_correspondence_skill.py) · [openai.yaml](./agents/openai.yaml) · [LICENSE](./LICENSE)

---

## 命令行用法 / CLI Usage (Zero Dependencies, Python 3.10+)

### 1. Inspect Exact Input JSON Schemas / 查看输入 JSON 结构

```bash
python scripts/build_correspondence_docx.py --print-schema initial_cover_letter
python scripts/build_correspondence_docx.py --print-schema revision_cover_letter
python scripts/build_correspondence_docx.py --print-schema response_to_reviewers
```

### 2. Generate Submission-Grade Word Documents / 一键生成规范 `.docx`

```bash
# Initial Submission Cover Letter (A4 default; use --paper letter or letter_compact for US journals)
python scripts/build_correspondence_docx.py \
  --input payload_initial.json \
  --output Cover_Letter_Initial.docx \
  --mode initial_cover_letter \
  --paper a4

# Revision Cover Letter (Tier 1 concise, Tier 2 major, or Tier 3 resubmission/transfer/appeal)
python scripts/build_correspondence_docx.py \
  --input payload_revision.json \
  --output Cover_Letter_Revision.docx \
  --mode revision_cover_letter

# Point-by-Point Response to Reviewers (--blue-theme modern [#002FFE] or classic [#0070C0])
python scripts/build_correspondence_docx.py \
  --input payload_response.json \
  --output Response_to_Reviewers.docx \
  --mode response_to_reviewers \
  --blue-theme modern
```

Inline prose markup supported in JSON text fields: `**bold**`, `*italic*`, `***bold italic***`, `^{superscript}`, and `_{subscript}` (bare `_` remains literal so accidental code variables are caught by the auditor).

### 3. Run Dual OOXML + Stance Audit / 运行格式与立场双模审计

```bash
# Audit Initial Cover Letter (.docx, .md, or .txt)
python scripts/audit_correspondence.py \
  --mode initial_cover_letter Cover_Letter_Initial.docx \
  --json-out audit_initial.json

# Audit Revision Cover Letter
python scripts/audit_correspondence.py \
  --mode revision_cover_letter Cover_Letter_Revision.docx

# Audit Isolated Single-Reviewer Response (enforces strict mutual reviewer blindness)
python scripts/audit_correspondence.py \
  --mode response_to_reviewers Response_to_Reviewer_1.docx \
  --blue-theme modern \
  --isolated-reviewer \
  --reviewer-num 1 \
  --json-out audit_r1.json

# Audit Combined Multi-Reviewer Response
python scripts/audit_correspondence.py \
  --mode response_to_reviewers Response_to_Reviewers.docx \
  --blue-theme any
```

Exit codes: `0` for `STATUS: READY` (`FAIL=0, WARN=0`) or `STATUS: PASS_WITH_WARNINGS` (`FAIL=0, WARN>0`); `1` for `STATUS: FAIL` (`FAIL>0`). In `response_to_reviewers` mode, prose-hygiene and stance checks automatically exclude verbatim reviewer comments so original referee wording never triggers false positives.

### 4. Run Self-Test Suite / 运行自动化自检

```bash
python tests/test_correspondence_skill.py
```

---

## 安装方式 / Installation (Antigravity & Codex)

### Antigravity

Copy or clone this directory into your global Antigravity skills folder:

```bash
# macOS / Linux
git clone <repo-url> ~/.gemini/config/skills/bopeng-coverletter-and-response

# Windows (PowerShell)
Copy-Item -Recurse -Path .\bopeng-coverletter-and-response -Destination "$HOME\.gemini\config\skills\bopeng-coverletter-and-response"
```

### Codex

Copy or clone this directory into your Codex skills folder (including `agents/openai.yaml` for UI metadata):

```bash
# macOS / Linux
git clone <repo-url> ~/.codex/skills/bopeng-coverletter-and-response

# Windows (PowerShell)
Copy-Item -Recurse -Path .\bopeng-coverletter-and-response -Destination "$HOME\.codex\skills\bopeng-coverletter-and-response"
```

Invoke directly via natural prompts in English or Chinese (e.g., `"Write a Tier 2 major revision cover letter and isolated blue-black Word responses to reviewers"` or `"按规范生成投稿信 / 大修返修信 / 蓝黑 Word 审稿回复信"`) or with `$bopeng-coverletter-and-response`.

---

## 技能生态分工 / Ecosystem Division of Labor

| Skill | Core Scope (核心职责) | When to Hand Off (边界与衔接) |
|---|---|---|
| **`bopeng-coverletter-and-response`** *(This Repo)* | Initial Cover Letters, Revision Cover Letters (Tiers 1–3), and blue-black Word Responses to Reviewers (OOXML builder + auditor). | Treats frozen clean manuscript, SI, and figures as read-only inputs; owns correspondence drafting and Word production exclusively. |
| **`calibrated-scientific-defense`** | Pre-submission claim-boundary defense and **manuscript-side** anti-accretion surgical revisions (`track_changes_writer.py`, `defense_stance_audit.py`). | Run first to edit the manuscript `.docx` with minimal tracked changes, freeze the clean manuscript, then return here to produce the revision correspondence package. |
| **`bopeng-manuscript-formatting-and-rules`** | Full **manuscript** hard Word formatting, IMRaD drafting floors, OMML equations, and APA 7 bibliography layout. | Owns manuscript body typography; this skill inherits its `1.0 pt / 0.75 pt` three-line table weights for correspondence tables. |
| **`human-plain-scientific-writing`** | Plain-English smoothing of **manuscript** sections with strict per-section word-count parity and citation-field protection. | Use to clarify manuscript prose; do not use for correspondence layout or response-table generation. |
| **`scientific-editage-style`** | Mechanical Editage-style word-boundary **manuscript** copyediting (`COARSE`/`FINE`) with zero layout modification. | Use strictly for protected copyediting on existing manuscript `.docx` files. |

---

## Privacy & License

All examples, schemas, and test fixtures in this repository are **100% synthetic** and contain zero personal paths, author identities, manuscript IDs, or unpublished research data. Released under the [MIT License](./LICENSE).
