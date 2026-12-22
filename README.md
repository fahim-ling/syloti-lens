# SylotiLens: Historical Punctuation and Scribal Stylometry in Syloti Nagri with OpenType Rendering Diagnostics and Tooling

| Field | Details |
| :--- | :--- |
| **Author** | Fahim Ahmed (`fahim-ling`) |
| **Role** | Independent Researcher |
| **Lab** | SylotiLens Lab (SYLHEX Research) |
| **Repository** | `syloti-lens` |
| **Status** | Active · Early Stage (Dual-Track) |
| **Format** | UTF-8 TSV |
| **Track 1 (`schema/`)** | [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) |
| **Track 2 (`rendering/`)** | [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0) |

**Links**  
Website: [sylhex.pages.dev](https://sylhex.pages.dev/)  
Workbench: [SYLHEX Research](https://sylhex-research.ai.studio)  
Portfolio: [fahim-ling.github.io](https://fahim-ling.github.io/)  
GitHub: [github.com/fahim-ling](https://github.com/fahim-ling)  
Hugging Face: [huggingface.co/fahim-ling](https://huggingface.co/fahim-ling)  
LinkedIn: [linkedin.com/in/fahim-ling](https://www.linkedin.com/in/fahim-ling)  
ORCID: [0009-0001-5383-1081](https://orcid.org/0009-0001-5383-1081)

> [!NOTE]
> **Scope & Evidence Boundary:** SylotiLens starts with observable script profiling, verifiable punctuation boundaries, and non-destructive normalization—not premature psychological claims before real annotated data exists. It serves as long-term archival and script-aware tooling infrastructure rather than an immediate clinical or social product. Private working transcriptions and logs stay inside `syloti-lens-db` and `syloti-lens-vault`.

## 1. Why This Project Exists

Historical Syloti Nagri *Puthi* manuscripts mark rhythm, breath pauses, and refrain boundaries with specialized punctuation that modern NLP pipelines routinely strip out as noise. Notably, `U+A828–U+A82B`—listed officially in Unicode as **Poetry Marks 1–4**—are widely recognized in traditional Sylheti *Puthi* culture as flower-shaped punctuation (*flower punctuation* / *phul*), appearing alongside `U+2055` (*Flower Punctuation Mark* / *Ful Dari*), `।`, and `॥`.

At the same time, this work cannot stay purely theoretical. When you actually type or render Syloti Nagri on modern phones and browsers, broken Hasanta conjuncts and inconsistent font shaping distort the very text you are trying to preserve. **SylotiLens** pairs both sides inside one early-stage repository:
- **Stylometric & Archival Core (`schema/`, `CC BY-NC 4.0`):** Documents historical mark usage and segmentation boundaries cleanly, keeping verbatim manuscript text separate from normalized baselines.
- **OpenType Rendering Diagnostics (`rendering/`, `Apache License 2.0`):** Provides reproducible test cases and a font matrix for Hasanta (`U+A806`, `U+A82C`), conjuncts, and fallback bugs so font engineers and tool builders can fix them openly.

## 2. Repository Split Across SYLHEX Research

| Repository | Visibility | Purpose |
| :--- | :--- | :--- |
| `syloti-lens` | Public | Open schema templates (`schema/`), rendering diagnostics (`rendering/`), docs, and validator scripts |
| `syloti-lens-db` | Private SSOT | Working *Puthi* transcriptions, annotated corpora, and local validation (`data/`, `All Rights Reserved`) |
| `syloti-lens-vault` | Private Vault | Cold snapshots and append-only metadata logs (`backups/`, `All Rights Reserved`) |

*(Because `rendering/` carries its own `LICENSE` and `README.md`, font developers can fork, test, or split it out cleanly without touching the non-commercial corpus specs.)*

## 3. Track 1: 7-Mark Punctuation Inventory (`schema/`)

Observed script and Unicode facts (`[Observed / Source-Backed]`) are kept strictly separate from working analytical interpretations (`[Researcher Normalization / Working Hypothesis]`).

| Glyph | Unicode Name | Code Point | Script / Historical Role (`[Observed / Source-Backed]`) | Normalization / Working Note (`[Researcher Normalization / Working Hypothesis]`) |
| :---: | :--- | :---: | :--- | :--- |
| `꠨` | SYLOTI NAGRI POETRY MARK-1 | `U+A828` | Poetry/metrical mark in Syloti Nagri block (`U+A800–U+A82F`); locally known as *flower punctuation* / *phul* | Normalizes toward `,` in standardized MT baselines; exact individual pause interval distinguishing marks 1–4 remains unverified |
| `꠩` | SYLOTI NAGRI POETRY MARK-2 | `U+A829` | Poetry/metrical mark in Syloti Nagri block (`U+A800–U+A82F`); locally known as *flower punctuation* / *phul* | Normalizes toward `,` (or `;`) in standardized MT baselines; exact individual pause interval distinguishing marks 1–4 remains unverified |
| `꠪` | SYLOTI NAGRI POETRY MARK-3 | `U+A82A` | Poetry/metrical mark in Syloti Nagri block (`U+A800–U+A82F`); locally known as *flower punctuation* / *phul* | Normalizes toward `।` in standardized MT baselines; exact individual pause interval distinguishing marks 1–4 remains unverified |
| `꠫` | SYLOTI NAGRI POETRY MARK-4 | `U+A82B` | Poetry/metrical mark in Syloti Nagri block (`U+A800–U+A82F`); locally known as *flower punctuation* / *phul* | Normalizes toward `।` in standardized MT baselines; exact individual pause interval distinguishing marks 1–4 remains unverified |
| `⁕` | FLOWER PUNCTUATION MARK (*Ful Dari*) | `U+2055` | General Punctuation mark used as title ornament, *dhua* refrain marker, and verse splitter alongside `॥` | Normalizes toward `।` in standardized MT baselines; historical prose use as an English-style full stop is unattested |
| `।` | DEVANAGARI DANDA (*Dari*) | `U+0964` | Standard Indic prose/verse sentence boundary mark | Main standardized sentence delimiter in modern normalized Syloti Nagri NLP text |
| `॥` | DEVANAGARI DOUBLE DANDA (*Danda Beri*) | `U+0965` | Standard Indic double verse/stanza boundary mark | Major boundary or stanza closure marker used alongside `⁕` in historical verse contexts |

### Hasanta Distinction (Track 1 vs. Track 2)

`U+A806` (SYLOTI NAGRI SIGN HASANTA) and `U+A82C` (SYLOTI NAGRI SIGN ALTERNATE HASANTA) are **not** punctuation marks:
- In **Track 1 (`schema/`):** Explicitly excluded from punctuation extraction and counting.
- In **Track 2 (`rendering/`):** Primary test targets for OpenType conjunct shaping, ligatures, and fallback regressions.

## 4. Repository Layout & Validation

```text
syloti-lens/
├── README.md
├── index.html
├── CITATION.cff
├── robots.txt
├── sitemap.xml
├── validate_tsv.py
├── test_validate_tsv.py
├── schema/                                  (CC BY-NC 4.0)
│   ├── nagri_affective_corpus.tsv           (12 columns)
│   ├── nagri_punctuation_grammar.tsv        (11 columns)
│   └── nagri_punctuation_sources.tsv        (6 columns)
└── rendering/                               (Apache License 2.0)
    ├── LICENSE
    ├── README.md
    ├── syloti_rendering_cases.tsv           (10 columns)
    └── syloti_font_matrix.tsv               (6 columns)
```

Run the dual-mode validator and unit tests from the repository root (`validate_tsv.py` checks `schema/` + `rendering/` in `syloti-lens` and `data/` in `syloti-lens-db`):

```bash
python3 validate_tsv.py
python3 -m unittest test_validate_tsv.py
```

### Data Hygiene Rules
- **Plain UTF-8 TSV:** Single-line rows; replace internal tabs and newlines with spaces.
- **Blank over fillers:** Missing or unverified cells stay strictly empty (`""` / `\t\t`). Never use `null`, `N/A`, `NaN`, or `undefined`.
- **Non-destructive normalization:** Verbatim manuscript text (`sylheti_nagri_raw`) is never overwritten by normalized text (`sylheti_nagri_norm`).

### Track 1 Table Headers (`schema/`)
- **`nagri_affective_corpus.tsv` (12 cols):** `record_id`, `ref_sentence_id`, `source_id`, `sylheti_nagri_raw`, `sylheti_nagri_norm`, `target_marks`, `whitespace_pattern`, `historical_prosodic_role`, `cognitive_affective_role`, `researcher_normalization`, `validation_status`, `notes`
- **`nagri_punctuation_grammar.tsv` (11 cols):** `mark_id`, `glyph`, `unicode_codepoint`, `unicode_name`, `historical_prosodic_role`, `cognitive_affective_role`, `norm_target`, `space_rule`, `mixed_period_flag`, `evidence_level`, `notes`
- **`nagri_punctuation_sources.tsv` (6 cols):** `source_id`, `title`, `archive_or_repo`, `script_type`, `edition_year`, `notes`

### Track 2 Table Headers (`rendering/`)
- **`syloti_rendering_cases.tsv` (10 cols):** `case_id`, `category`, `input_text`, `codepoints_hex`, `expected_behavior`, `observed_status`, `font_name`, `engine_env`, `severity`, `notes`
- **`syloti_font_matrix.tsv` (6 cols):** `font_id`, `font_name`, `version`, `license`, `hasanta_support`, `notes`

## 5. Contributing & License

- Found a broken Syloti Nagri conjunct, matra reorder, or missing glyph? Open an issue or PR inside `rendering/` (`Apache License 2.0`).
- Have verified *Puthi* citations or feedback on historical punctuation behavior? Reach out via [GitHub Issues](https://www.google.com/search?q=https%3A%2F%2Fgithub.com%2Ffahim-ling%2Fsyloti-lens%2Fissues) or email `contact.fahim.ling@gmail.com`.

### License
- **Track 1 (`schema/` & research documentation):** [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) (credit **Fahim Ahmed / `fahim-ling`**).
- **Track 2 (`rendering/` & validator scripts):** [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0).
- **Private Corpora, Working DB & Vaults (`syloti-lens-db`, `syloti-lens-vault`):** All Rights Reserved.
- **Commercial Licensing (Track 1 / private data):** Email `contact.fahim.ling@gmail.com`.

### Citation

```bibtex
@misc{ahmed2026sylotilens,
  author       = {Ahmed, Fahim},
  title        = {SylotiLens: Historical Punctuation and Scribal Stylometry in Syloti Nagri with OpenType Rendering Diagnostics and Tooling},
  year         = {2026},
  version      = {1.0.0},
  publisher    = {GitHub},
  url          = {https://github.com/fahim-ling/syloti-lens},
  note         = {SYLHEX Research; ORCID: 0009-0001-5383-1081}
}
```
