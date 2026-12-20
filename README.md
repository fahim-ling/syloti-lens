# Syloti Nagri Punctuation & Stylometry

[](https://creativecommons.org/licenses/by-nc/4.0/)
[](https://fahim-ling.github.io/syloti-nagri-punctuation-stylometry/)

A long-term linguistic and stylometric reference for **7 historical punctuation marks** (`꠨`, `꠩`, `꠪`, `꠫`, `⁕`, `।`, `॥`) in Syloti Nagri *Puthi* literature, Unicode normalization, and low-resource Sylheti NLP under **SYLHEX Research**.

> **Notice:** This repository serves strictly as public documentation and an open Unicode reference for an ongoing research initiative. Working datasets, annotated manuscript corpora, internal database schemas, and unpublished or in-progress research papers are intentionally kept private outside this repository.

## Research Motivation

Sylheti is my mother tongue, and historical Syloti Nagri *Puthi* manuscripts preserve poetic rhythm, breath pauses, refrain markers, and structural boundaries through specialized punctuation marks. In conventional NLP preprocessing pipelines, these marks are frequently discarded as noise—erasing key structural features of the text. Conversely, leaving them unstandardized inside parallel translation data weakens alignment and tokenization baselines.

By separating verbatim historical preservation from standardized evaluation baselines, this initiative focuses on three core goals:

- **Unicode stability:** Documenting how Syloti Nagri poetry and flower punctuation behave under `NFC`, `NFD`, `NFKC`, and `NFKD` normalization.
- **Digital accessibility:** Making historical *Puthi* punctuation readable, searchable, and analyzable in modern software rather than locked inside fragile scans.
- **Reproducible documentation:** Building a transparent, evidence-grounded reference without overclaiming from small or unverified samples.

## Target Punctuation Inventory (7 Marks)

Observed script and Unicode facts (`[Observed / Source-Backed]`) are kept strictly separate from working analytical interpretations and normalization choices (`[Researcher Normalization / Working Hypothesis]`).

| Glyph | Unicode Name | Code Point | Script / Historical Role (`[Observed / Source-Backed]`) | Normalization / Working Note (`[Researcher Normalization / Working Hypothesis]`) |
| :---: | :--- | :---: | :--- | :--- |
| `꠨` | SYLOTI NAGRI POETRY MARK-1 | `U+A828` | Poetry/metrical mark in the Syloti Nagri block (`U+A800–U+A82F`) | Normalizes toward `,` in standardized MT baselines; exact individual pause interval distinguishing marks 1–4 remains unverified |
| `꠩` | SYLOTI NAGRI POETRY MARK-2 | `U+A829` | Poetry/metrical mark in the Syloti Nagri block (`U+A800–U+A82F`) | Normalizes toward `,` (or `;`) in standardized MT baselines; exact individual pause interval distinguishing marks 1–4 remains unverified |
| `꠪` | SYLOTI NAGRI POETRY MARK-3 | `U+A82A` | Poetry/metrical mark in the Syloti Nagri block (`U+A800–U+A82F`) | Normalizes toward `।` in standardized MT baselines; exact individual pause interval distinguishing marks 1–4 remains unverified |
| `꠫` | SYLOTI NAGRI POETRY MARK-4 | `U+A82B` | Poetry/metrical mark in the Syloti Nagri block (`U+A800–U+A82F`) | Normalizes toward `।` in standardized MT baselines; exact individual pause interval distinguishing marks 1–4 remains unverified |
| `⁕` | FLOWER PUNCTUATION MARK (*Ful Dari*) | `U+2055` | General Punctuation block mark used as page/title ornament, *dhua* refrain marker, and verse splitter alongside `॥` | Normalizes toward `।` in standardized MT baselines; historical prose use as an English-style full stop is unattested |
| `।` | DEVANAGARI DANDA (*Dari*) | `U+0964` | Standard Indic prose/verse sentence boundary mark | Main standardized sentence delimiter in modern normalized Syloti Nagri NLP text |
| `॥` | DEVANAGARI DOUBLE DANDA (*Danda Beri*) | `U+0965` | Standard Indic double verse/stanza boundary mark | Major boundary or stanza closure marker used alongside `⁕` in historical verse contexts |

### Explicit Script Exclusions

Diacritic and Hasanta code points in the Syloti Nagri block—specifically **`U+A806`** (SYLOTI NAGRI SIGN HASANTA) and **`U+A82C`** (SYLOTI NAGRI SIGN ALTERNATE HASANTA)—are **not** punctuation marks and are explicitly excluded from punctuation extraction and counting.

## Repository Boundaries & Data Hygiene

| Scope | Status | What Lives Here |
| :--- | :--- | :--- |
| **Public (This Repository)** | Open Reference | 7-mark Unicode specification (`U+A828–U+A82B`, `U+2055`, `U+0964`, `U+0965`), script exclusions, project scope, and non-destructive normalization guidelines |
| **Private (External Storage)** | Intentionally Private | Annotated *Puthi* corpora, working TSV datasets, metadata archives, draft/unpublished papers, and private vault backups |

**Core Data Hygiene Principles:**

- **Non-Destructive Normalization:** Experimental or standardized punctuation mappings never overwrite verbatim historical transcriptions (`sylheti_nagri_raw` is always kept separate from `sylheti_nagri_norm`).
- **Two-Layer Evidential Separation:** Observed script/Unicode behavior and manuscript evidence are documented separately from working cognitive, affective, or prosodic hypotheses.
- **Clean Encoding:** Structured tabular records use plain `UTF-8 TSV`; empty or unverified cells are stored strictly as blank strings (`""`) rather than `"null"`, `"N/A"`, or `"unknown"`.

## Research Status & Roadmap

- **Phase 1 — Foundation (Current):** Consolidating the 7-mark Unicode reference table, maintaining non-destructive segmentation and whitespace-audit guards, and stabilizing curation workflows inside SYLHEX Research.
- **Phase 2 — Long-Term Curation (Ongoing):** Incrementally indexing *Puthi* lines, documenting whitespace attachment and co-occurrence patterns, and verifying consistency across editions.
- **Phase 3 — Open Documentation (Future):** Publishing curated public benchmark subsets, formal findings, and Unicode/orthography notes once sufficient verified data has been collected.

## Quickstart

```bash
git clone https://github.com/fahim-ling/syloti-nagri-punctuation-stylometry.git
cd syloti-nagri-punctuation-stylometry
git status
```

## Researcher & Links

- **Lead Researcher:** Fahim Ahmed (`fahim-ling`) · [ORCID: 0009-0001-5383-1081](https://orcid.org/0009-0001-5383-1081)
- **Website:** [sylhex.pages.dev](https://sylhex.pages.dev/)
- **Project Page:** [fahim-ling.github.io/syloti-nagri-punctuation-stylometry](https://fahim-ling.github.io/syloti-nagri-punctuation-stylometry/)
- **Workbench:** [SYLHEX Research](https://sylhex-research.ai.studio)
- **Portfolio:** [fahim-ling.github.io](https://fahim-ling.github.io)
- **GitHub:** [github.com/fahim-ling](https://github.com/fahim-ling) · **Hugging Face:** [huggingface.co/fahim-ling](https://huggingface.co/fahim-ling)

## Citation

```bibtex
@misc{fahimling_syloti_nagri_punctuation,
  author       = {Ahmed, Fahim},
  title        = {Syloti Nagri Punctuation and Stylometry: Unicode Reference and Initial Framework},
  year         = {2026},
  howpublished = {\url{https://github.com/fahim-ling/syloti-nagri-punctuation-stylometry}},
  note         = {Ongoing long-term research under SYLHEX Research (fahim-ling)}
}
```

## License

Licensed under [Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0)](https://creativecommons.org/licenses/by-nc/4.0/) · **Fahim Ahmed (`fahim-ling`) / SYLHEX Research**.
