# SylotiLens: Historical Punctuation and Scribal Stylometry in Syloti Nagri with OpenType Rendering Diagnostics & Tooling

`Repository: syloti-nagri-lab` · `Status: Active (Dual-Track)` · `Format: UTF-8 TSV` · `Track 1: CC BY-NC 4.0` · `Track 2 (rendering/): Apache License 2.0`

---

Hi, I'm **Fahim Ahmed** (`fahim-ling`), an independent researcher from Bangladesh working on Sylheti, Syloti Nagri, and low-resource NLP under **SYLHEX Research**.

Sylheti is my mother tongue, and historical Syloti Nagri *Puthi* manuscripts preserve poetic rhythm, breath pauses, and refrain markers through specialized punctuation marks that modern NLP pipelines routinely throw away as noise. Notably, `U+A828–U+A82B`—officially listed in Unicode as **Poetry Marks 1–4**—are widely cherished in traditional Sylheti *Puthi* culture as flower-shaped punctuation (*flower punctuation* / *phul*), appearing alongside `U+2055` (*Flower Punctuation Mark* / *Ful Dari*). At the same time, if you actually try to type or display Syloti Nagri across real phones and browsers today, broken Hasanta conjuncts and inconsistent font shaping turn simple reading into a headache.

**SylotiLens** brings both sides together inside one clean, dual-track repository (`syloti-nagri-lab`)—without letting the linguistic research and the font-engineering tests get in each other's way.

---

## Dual-Track Architecture

| Track | Folder | License | Purpose |
| :--- | :--- | :--- | :--- |
| **Track 1 — Punctuation & Stylometry** | `schema/` | `CC BY-NC 4.0` | 7-mark historical *Puthi* punctuation reference, Unicode normalization (`NFC`/`NFD`/`NFKC`/`NFKD`), and non-destructive TSV templates |
| **Track 2 — OpenType Rendering Diagnostics & Tooling** | `rendering/` | `Apache License 2.0` | Minimal reproducible test cases for Hasanta conjuncts (`U+A806`, `U+A82C`), vowel-sign reordering, and cross-font/browser shaping regressions |

**Repository split across SYLHEX Research:**
- **Public showcase (`syloti-nagri-lab`):** Open schema templates (`schema/`), rendering diagnostics (`rendering/`), docs, and citation metadata.
- **Private SSOT (`syloti-nagri-lab-db`):** Working *Puthi* transcriptions, annotated corpora, and validation scripts (`data/`, `All Rights Reserved`).
- **Private Vault (`syloti-nagri-lab-vault`):** Cold snapshots and append-only metadata logs (`backups/`, `All Rights Reserved`).

*(Because `rendering/` carries its own `LICENSE` and `README.md`, font developers and engineers can fork, patch, or split it out cleanly without touching the non-commercial corpus specs.)*

---

## Track 1: 7-Mark Punctuation Inventory (`schema/`)

Observed script and Unicode facts (`[Observed / Source-Backed]`) are kept strictly separate from working analytical interpretations (`[Researcher Normalization / Working Hypothesis]`). In the table below, `U+A828–U+A82B` retain their official Unicode names (*Poetry Mark 1–4*), while reflecting their traditional Sylheti *Puthi* designation as flower-shaped punctuation (*flower punctuation* / *phul*).

| Glyph | Unicode Name | Code Point | Script / Historical Role (`[Observed / Source-Backed]`) | Normalization / Working Note (`[Researcher Normalization / Working Hypothesis]`) |
| :---: | :--- | :---: | :--- | :--- |
| `꠨` | SYLOTI NAGRI POETRY MARK-1 | `U+A828` | Poetry/metrical mark in Syloti Nagri block (`U+A800–U+A82F`); locally known as *flower punctuation* / *phul* | Normalizes toward `,` in standardized MT baselines; exact individual pause interval distinguishing marks 1–4 remains unverified |
| `꠩` | SYLOTI NAGRI POETRY MARK-2 | `U+A829` | Poetry/metrical mark in Syloti Nagri block (`U+A800–U+A82F`); locally known as *flower punctuation* / *phul* | Normalizes toward `,` (or `;`) in standardized MT baselines; exact individual pause interval distinguishing marks 1–4 remains unverified |
| `꠪` | SYLOTI NAGRI POETRY MARK-3 | `U+A82A` | Poetry/metrical mark in Syloti Nagri block (`U+A800–U+A82F`); locally known as *flower punctuation* / *phul* | Normalizes toward `।` in standardized MT baselines; exact individual pause interval distinguishing marks 1–4 remains unverified |
| `꠫` | SYLOTI NAGRI POETRY MARK-4 | `U+A82B` | Poetry/metrical mark in Syloti Nagri block (`U+A800–U+A82F`); locally known as *flower punctuation* / *phul* | Normalizes toward `।` in standardized MT baselines; exact individual pause interval distinguishing marks 1–4 remains unverified |
| `⁕` | FLOWER PUNCTUATION MARK (*Ful Dari*) | `U+2055` | General Punctuation mark used as title ornament, *dhua* refrain marker, and verse splitter alongside `॥` | Normalizes toward `।` in standardized MT baselines; historical prose use as an English-style full stop is unattested |
| `।` | DEVANAGARI DANDA (*Dari*) | `U+0964` | Standard Indic prose/verse sentence boundary mark | Main standardized sentence delimiter in modern normalized Syloti Nagri NLP text |
| `॥` | DEVANAGARI DOUBLE DANDA (*Danda Beri*) | `U+0965` | Standard Indic double verse/stanza boundary mark | Major boundary or stanza closure marker used alongside `⁕` in historical verse contexts |

### Important Hasanta Distinction (Track 1 vs. Track 2)

`U+A806` (SYLOTI NAGRI SIGN HASANTA) and `U+A82C` (SYLOTI NAGRI SIGN ALTERNATE HASANTA) are **not** punctuation marks:
- In **Track 1 (`schema/`):** They are **explicitly excluded** from punctuation extraction and counting.
- In **Track 2 (`rendering/`):** They are **primary test targets** for OpenType conjunct shaping, ligatures, and fallback regressions.

---

## Repository Layout

```text
syloti-nagri-lab/
├── README.md
├── index.html
├── CITATION.cff
├── robots.txt
├── sitemap.xml
├── schema/                                  (CC BY-NC 4.0)
│   ├── nagri_affective_corpus.tsv           (12 columns)
│   ├── nagri_punctuation_grammar.tsv        (11 columns)
│   └── nagri_punctuation_sources.tsv              (6 columns)
└── rendering/                               (Apache License 2.0)
    ├── LICENSE
    ├── README.md
    ├── syloti_rendering_cases.tsv           (10 columns)
    └── syloti_font_matrix.tsv               (6 columns)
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

---

## Contributing

- Found a broken Syloti Nagri conjunct, matra reorder, or missing glyph in a font or browser? Open an issue or PR inside `rendering/` (`Apache License 2.0`).
- Have verified *Puthi* citations or feedback on historical punctuation behavior? Reach out via [GitHub Issues](https://www.google.com/search?q=https%3A%2F%2Fgithub.com%2Ffahim-ling%2Fsyloti-nagri-lab%2Fissues) or email `contact.fahim.ling@gmail.com`.

---

## Author & Links

- **Author:** Fahim Ahmed (`fahim-ling`) — Independent Researcher
- **Website:** [sylhex.pages.dev](https://sylhex.pages.dev/)
- **Workbench:** [SYLHEX Research](https://sylhex-research.ai.studio)
- **Portfolio:** [fahim-ling.github.io](https://fahim-ling.github.io)
- **GitHub:** [github.com/fahim-ling](https://github.com/fahim-ling)
- **Hugging Face:** [huggingface.co/fahim-ling](https://huggingface.co/fahim-ling)
- **LinkedIn:** [linkedin.com/in/fahim-ling](https://www.linkedin.com/in/fahim-ling)
- **ORCID:** [0009-0001-5383-1081](https://orcid.org/0009-0001-5383-1081)
- **Email:** `contact.fahim.ling@gmail.com`

---

## License

- **Track 1 (`schema/` & research documentation):** [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) (Attribution–NonCommercial; credit **Fahim Ahmed / `fahim-ling`**).
- **Track 2 (`rendering/`):** [Apache License 2.0](https://www.google.com/search?q=https%3A%2F%2Fwww.apache.org%2Flicenses%2FLICENSE-2.0) (open for font designers, browser engineers, and companies to fork, test, and contribute fixes with attribution and patent clarity).
- **Private Corpora, Working DB & Vaults:** All Rights Reserved.
- **Commercial Licensing (Track 1 / private data):** Email `contact.fahim.ling@gmail.com`.

---

## Citation

```bibtex
@misc{ahmed2026sylotilens,
  author       = {Ahmed, Fahim},
  title        = {SylotiLens: Historical Punctuation and Scribal Stylometry in Syloti Nagri with OpenType Rendering Diagnostics \& Tooling},
  year         = {2026},
  version      = {1.0.0},
  publisher    = {GitHub},
  url          = {https://github.com/fahim-ling/syloti-nagri-lab},
  note         = {SYLHEX Research; ORCID: 0009-0001-5383-1081}
}
```
