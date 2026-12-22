# SylotiLens: OpenType Rendering Diagnostics & Tooling (`rendering/`)

This directory is **Track 2** of **SylotiLens** (`syloti-nagri-lab`). It tracks how the Syloti Nagri Unicode block (`U+A800–U+A82F`) actually renders across fonts, browsers, and HarfBuzz shaping engines—especially around conjuncts, vowel signs, and Hasanta behavior (`U+A806` vs. `U+A82C`).

Unlike Track 1 (`schema/`), which holds historical punctuation and scribal stylometry specifications under `CC BY-NC 4.0`, everything inside `rendering/` is licensed under **Apache License 2.0** so font engineers, OS maintainers, and open-source tool builders can freely reuse test cases, diagnostic matrices, and future scripts.

## Why Keep This Track Separate?

Punctuation research and OpenType shaping diagnostics answer different questions and serve different people:

- **Track 1 (`schema/`)**: Focuses on the seven historical punctuation marks (`꠨`, `꠩`, `꠪`, `꠫`, `⁕`, `।`, `॥`). Hasanta characters (`U+A806`, `U+A82C`) are explicitly excluded from Track 1 punctuation counts.
- **Track 2 (`rendering/`)**: Focuses directly on shaping, ligatures, mark attachment, glyph substitution, fallback behavior, and Hasanta (`U+A806` / `U+A82C`) handling in real text pipelines.

Keeping both under one repository (`syloti-nagri-lab`) avoids splitting effort across extra projects while still keeping their schemas, licenses, and validation rules cleanly separated.

## Files in This Directory

| File | Columns | Purpose |
| :--- | :---: | :--- |
| `syloti_rendering_cases.tsv` | 10 | Structured diagnostic cases covering codepoint sequences, expected shaping behavior, observed status, font, engine, and severity. |
| `syloti_font_matrix.tsv` | 6 | Font inventory tracking version, license, Hasanta support status, and known rendering notes. |
| `LICENSE` | — | Apache License 2.0 covering all files inside `rendering/`. |

## Column Specifications

### `syloti_rendering_cases.tsv` (10 columns)
`case_id`, `category`, `input_text`, `codepoints_hex`, `expected_behavior`, `observed_status`, `font_name`, `engine_env`, `severity`, `notes`

### `syloti_font_matrix.tsv` (6 columns)
`font_id`, `font_name`, `version`, `license`, `hasanta_support`, `notes`

## Future Extraction Option

Because `rendering/` is self-contained with its own `LICENSE` and `README.md`, it can be split into a standalone repository later without losing git history:

```bash
git subtree split -P rendering -b rendering-standalone
```

## Project Links & Contact

- **Website:** https://sylhex.pages.dev/
- **Portfolio:** https://fahim-ling.github.io
- **Repository:** https://github.com/fahim-ling/syloti-nagri-lab
- **ORCID:** https://orcid.org/0009-0001-5383-1081
- **Contact:** contact.fahim.ling@gmail.com

Copyright 2026 Fahim Ahmed (`fahim-ling`). Licensed under the Apache License, Version 2.0.
