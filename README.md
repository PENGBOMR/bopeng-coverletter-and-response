# `bopeng-coverletter-and-response` (V1.1)

**Submission-Grade Academic Cover Letters & Evidence-Rich Blue-Black Word Responses to Reviewers**  
**学术期刊初投信、返修信与蓝黑证据型 Word 审稿回复信技能（含连续行号自动提取回填、零依赖 OOXML 生成器与双模审计脚本）**

`bopeng-coverletter-and-response` is a standalone Antigravity, Codex, and Claude Code skill for drafting, verifying, generating, and auditing academic journal correspondence across the full submission lifecycle:

1. **Initial Submission Cover Letter (`initial_cover_letter`)**: Strict 1-page, 6-part submission letter (`320–430` words) calibrated for Elsevier, Wiley, Springer, AGU, and Nature Portfolio, anchored in verified quantitative findings and truth-preserving declarations.
2. **Revision Cover Letter (`revision_cover_letter`)**: Three-tier editorial transmittal engine covering **Tier 1** concise minor revisions (`150–220` words), **Tier 2** substantive major revisions (`260–380` words), and **Tier 3** resubmissions (`3A`), journal transfers/cascades (`3B`), and evidence-based editorial appeals (`3C`) (`280–450` words, `1–1.5` pages).
3. **Point-by-Point Response to Reviewers (`response_to_reviewers`)**: Evidence-rich, calibrated black/blue Word responses supporting both **Isolated Per-Reviewer** standalone files (strict mutual reviewer blindness) and **Combined Single Word Files** (optional `Summary of Major Changes` three-line table + page breaks per reviewer), paired with automated continuous Word line-number extraction and verbatim quote backfill.

---

## 核心规范与工程能力 / Key Capabilities

- **Font Purity (`Times New Roman` 100%)**: Explicitly locked across all four OOXML slots (`w:ascii`, `w:hAnsi`, `w:cs`, `w:eastAsia`) in `word/styles.xml` and every text run.
- **High-Contrast Two-Ink Response System (蓝黑双色视觉分层)**: `#000000` Bold headings and verbatim unmodified Reviewer Comments paired with one locked Primary Author Blue (`#002FFE` modern default or `#0070C0` classic; never mixed, `#0000FF` banned) for Bold `Response: `, Regular reply prose, Bold location labels, and indented `9.0 pt` Italic verbatim manuscript quotations.
- **Automated Continuous Line Mapping (`map_manuscript_lines.py` + `export_word_lines.ps1`)**: Extracts real Microsoft Word continuous line numbers on a temporary copy of the clean manuscript (never editing the source `.docx`) or reads a cross-platform TSV/numbered-line map, verifies 100% verbatim quote parity (including line-break hyphenation and bounded `[...]` ellipses), rejects table-cell or SI line-number misuse, and backfills verified `Lines X–Y` (en dash) anchors into JSON.
- **Academic Three-Line Tables & Aspect-Locked Inline Figures**: Native `1.0 pt` (`sz="8"`) outer top/bottom rules, `0.75 pt` (`sz="6"`) header divider, zero vertical/body rules, pure white cell fill, `<w:tblHeader/>`, `<w:cantSplit/>`, and pure-stdlib PNG/JPG DrawingML embedding (`<= 14.0 cm`, aspect locked from file headers).
- **Zero Formatting Residue & Calibrated Stance**: Track changes OFF, `0` `<w:ins>`/`<w:del>`, `0` comments, `0` highlights, `0` `#EFEFEF` or cell shading, `0` consecutive blank spacers, plus automated stance, mutual-blindness (`--isolated-reviewer`), and code/privacy hygiene auditing.

Full exact twip, spacing, alignment, and audit tables live in [typography_and_layout_spec.md](./references/typography_and_layout_spec.md).

---

## 仓库结构 / Repository Structure

```text
bopeng-coverletter-and-response/
├── SKILL.md                                 # Skill router, 5-stage workflow, sibling handoff
├── README.md                                # Bilingual overview, CLI guide, installation
├── LICENSE                                  # MIT License
├── .gitignore                               # Python, OS, and local Word temp-file ignores
├── .gitattributes                           # Cross-platform LF line endings & binary markers
├── .github/workflows/validate.yml           # Multi-OS (Ubuntu + Windows) Python 3.10/3.13 CI
├── agents/
│   └── openai.yaml                          # Codex / Agent UI metadata
├── references/
│   ├── typography_and_layout_spec.md        # Single source of truth for OOXML twips, hex, tables, media, audit rules
│   ├── initial_cover_letter_guide.md        # 6-part initial cover letter manual & publisher matrix
│   ├── revision_cover_letter_guide.md       # 3-tier revision, resubmission, transfer, and appeal manual
│   ├── response_to_reviewers_guide.md       # 4-tier triage, adaptive depth A/B/C, line mapping, blindness manual
│   └── synthetic_exemplar_bank.md           # 100% synthetic ready-to-run JSON payload templates
├── scripts/
│   ├── export_word_lines.ps1                # Windows Word COM read-only continuous line-number & PDF exporter
│   ├── map_manuscript_lines.py              # Pure Python 3.10+ stdlib verbatim quote matcher & JSON line backfiller
│   ├── build_correspondence_docx.py         # Pure Python 3.10+ stdlib OOXML generator (all 3 modes)
│   └── audit_correspondence.py              # Pure Python 3.10+ stdlib OOXML + stance/hygiene/blindness auditor
└── tests/
    ├── test_correspondence_skill.py         # Zero-dependency end-to-end build, line-map, and defect test suite
    └── check_repo_hygiene.py                # Cross-platform syntax, bytecode, and privacy scanner for CI
```

Direct links: [SKILL.md](./SKILL.md) · [typography_and_layout_spec.md](./references/typography_and_layout_spec.md) · [initial_cover_letter_guide.md](./references/initial_cover_letter_guide.md) · [revision_cover_letter_guide.md](./references/revision_cover_letter_guide.md) · [response_to_reviewers_guide.md](./references/response_to_reviewers_guide.md) · [synthetic_exemplar_bank.md](./references/synthetic_exemplar_bank.md) · [export_word_lines.ps1](./scripts/export_word_lines.ps1) · [map_manuscript_lines.py](./scripts/map_manuscript_lines.py) · [build_correspondence_docx.py](./scripts/build_correspondence_docx.py) · [audit_correspondence.py](./scripts/audit_correspondence.py) · [test_correspondence_skill.py](./tests/test_correspondence_skill.py) · [openai.yaml](./agents/openai.yaml) · [LICENSE](./LICENSE)

---

## 命令行用法 / CLI Usage (Zero Third-Party Dependencies, Python 3.10+)

### 1. Inspect Exact Input JSON Schemas / 查看输入 JSON 结构

```bash
python scripts/build_correspondence_docx.py --print-schema initial_cover_letter
python scripts/build_correspondence_docx.py --print-schema revision_cover_letter
python scripts/build_correspondence_docx.py --print-schema response_to_reviewers
```

### 2. Verify Quotes & Backfill Word Continuous Line Numbers / 核验引文并自动回填连续行号

```bash
# Windows with Microsoft Word (read-only temp copy; also exports matching numbered PDF)
python scripts/map_manuscript_lines.py \
  --response-json response_r1_draft.json \
  --manuscript-docx Revised_Manuscript_Clean.docx \
  --export-tsv manuscript_lines.tsv \
  --export-pdf Revised_Manuscript_LineNumbered.pdf \
  --out-json response_r1_verified.json

# Cross-platform (Linux / macOS / CI) using pre-exported TSV or numbered text
python scripts/map_manuscript_lines.py \
  --response-json response_r1_draft.json \
  --line-map manuscript_lines.tsv \
  --out-json response_r1_verified.json

# Pre-delivery check-only gate (exit 0 = READY, exit 1 = stale/mismatched)
python scripts/map_manuscript_lines.py \
  --response-json response_r1_verified.json \
  --line-map manuscript_lines.tsv \
  --check-only
```

### 3. Generate Submission-Grade Word Documents / 一键生成规范 `.docx`

```bash
python scripts/build_correspondence_docx.py --input payload_initial.json --output Cover_Letter_Initial.docx --mode initial_cover_letter --paper a4
python scripts/build_correspondence_docx.py --input payload_revision.json --output Cover_Letter_Revision.docx --mode revision_cover_letter
python scripts/build_correspondence_docx.py --input response_r1_verified.json --output Response_to_Reviewer_1.docx --mode response_to_reviewers --blue-theme modern
```

### 4. Run Dual OOXML + Stance Audit / 运行格式与立场双模审计

```bash
python scripts/audit_correspondence.py --mode initial_cover_letter Cover_Letter_Initial.docx --json-out audit_initial.json
python scripts/audit_correspondence.py --mode revision_cover_letter Cover_Letter_Revision.docx
python scripts/audit_correspondence.py --mode response_to_reviewers Response_to_Reviewer_1.docx --blue-theme modern --isolated-reviewer --reviewer-num 1 --json-out audit_r1.json
python scripts/audit_correspondence.py --mode response_to_reviewers Response_to_Reviewers.docx --blue-theme any
```

Exit codes: `0` for `STATUS: READY` (`FAIL=0, WARN=0`) or `STATUS: PASS_WITH_WARNINGS` (`FAIL=0, WARN>0`); `1` for `STATUS: FAIL` (`FAIL>0`).

### 5. Run Self-Test Suite / 运行自动化自检

```bash
python -B tests/test_correspondence_skill.py
```

---

## 安装方式 / Installation

```bash
# Antigravity
git clone https://github.com/PENGBOMR/bopeng-coverletter-and-response.git ~/.gemini/config/skills/bopeng-coverletter-and-response

# Codex
git clone https://github.com/PENGBOMR/bopeng-coverletter-and-response.git ~/.codex/skills/bopeng-coverletter-and-response

# Shared agents directory
git clone https://github.com/PENGBOMR/bopeng-coverletter-and-response.git ~/.agents/skills/bopeng-coverletter-and-response
```

---

## 技能生态分工 / Ecosystem Division of Labor

| Skill | Core Scope (核心职责) | When to Hand Off (边界与衔接) |
|---|---|---|
| **`bopeng-coverletter-and-response`** *(This Repo)* | Initial Cover Letters, Revision Cover Letters (Tiers 1–3), and blue-black Word Responses to Reviewers (line mapper + OOXML builder + auditor). | Treats frozen clean manuscript, SI, and figures as read-only inputs; owns correspondence drafting and Word production exclusively. |
| **`calibrated-scientific-defense`** | Pre-submission claim-boundary defense and **manuscript-side** anti-accretion surgical revisions (`track_changes_writer.py`, `defense_stance_audit.py`). | Run first to edit the manuscript `.docx` with minimal tracked changes, freeze the clean manuscript, then return here to produce the revision correspondence package. |
| **`bopeng-manuscript-formatting-and-rules`** | Full **manuscript** hard Word formatting, 6,500–7,500-word IMRaD structure, OMML equations, and APA 7 bibliography layout. | Owns manuscript body typography; delegates standalone Cover Letters and Word Responses here. |
| **`human-plain-scientific-writing`** | Plain-English smoothing of **manuscript** sections with strict per-section word-count parity and citation-field protection. | Use to clarify manuscript prose; do not use for correspondence layout or response-table generation. |
| **`scientific-editage-style`** | Mechanical Editage-style word-boundary **manuscript** copyediting (`COARSE`/`FINE`) with zero layout modification. | Use strictly for protected copyediting on existing manuscript `.docx` files. |

---

## Privacy & License

All examples, schemas, and test fixtures in this repository are **100% synthetic** and contain zero personal paths, author identities, manuscript IDs, or unpublished research data. Released under the [MIT License](./LICENSE).
