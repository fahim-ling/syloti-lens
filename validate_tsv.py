#!/usr/bin/env python3
"""
validate_tsv.py — Dual-mode TSV validator for SylotiLens (syloti-nagri-lab & -db).

What it does:
  Validates all 5 UTF-8 TSV schemas across Track 1 (punctuation) and Track 2 (rendering).
Why it exists:
  Works seamlessly in both repositories with zero private data:
    - Private syloti-nagri-lab-db: validates working rows inside data/
    - Public syloti-nagri-lab: validates open schema headers inside schema/ and rendering/
How it behaves for the user:
  Prints clear per-file errors and exits 1 on failure, or prints a concise OK summary
  and exits 0 when every check passes.
"""

from __future__ import annotations

import pathlib
import sys
from typing import Dict, List, Set, Tuple

# Expected exact column headers for Track 1 (schema/) and Track 2 (rendering/)
TRACK_1_FILES: List[str] = [
    "nagri_affective_corpus.tsv",
    "nagri_punctuation_grammar.tsv",
    "nagri_punctuation_sources.tsv",
]

TRACK_2_FILES: List[str] = [
    "syloti_rendering_cases.tsv",
    "syloti_font_matrix.tsv",
]

EXPECTED_SCHEMAS: Dict[str, List[str]] = {
    "nagri_affective_corpus.tsv": [
        "record_id",
        "ref_sentence_id",
        "source_id",
        "sylheti_nagri_raw",
        "sylheti_nagri_norm",
        "target_marks",
        "whitespace_pattern",
        "historical_prosodic_role",
        "cognitive_affective_role",
        "researcher_normalization",
        "validation_status",
        "notes",
    ],
    "nagri_punctuation_grammar.tsv": [
        "mark_id",
        "glyph",
        "unicode_codepoint",
        "unicode_name",
        "historical_prosodic_role",
        "cognitive_affective_role",
        "norm_target",
        "space_rule",
        "mixed_period_flag",
        "evidence_level",
        "notes",
    ],
    "nagri_punctuation_sources.tsv": [
        "source_id",
        "title",
        "archive_or_repo",
        "script_type",
        "edition_year",
        "notes",
    ],
    "syloti_rendering_cases.tsv": [
        "case_id",
        "category",
        "input_text",
        "codepoints_hex",
        "expected_behavior",
        "observed_status",
        "font_name",
        "engine_env",
        "severity",
        "notes",
    ],
    "syloti_font_matrix.tsv": [
        "font_id",
        "font_name",
        "version",
        "license",
        "hasanta_support",
        "notes",
    ],
}

PRIMARY_KEY_COL: Dict[str, str] = {
    "nagri_affective_corpus.tsv": "record_id",
    "nagri_punctuation_grammar.tsv": "mark_id",
    "nagri_punctuation_sources.tsv": "source_id",
    "syloti_rendering_cases.tsv": "case_id",
    "syloti_font_matrix.tsv": "font_id",
}

# Blank-over-fillers rule: these standalone values are forbidden in any cell
FORBIDDEN_FILLERS: Set[str] = {"null", "n/a", "nan", "undefined", "tbd", "todo"}

# Track 1 closed-set validation status values
VALID_VALIDATION_STATUS: Set[str] = {"draft", "verified", "needs_check"}

# Hasanta codepoints are shaping marks (Track 2 only), never Track 1 punctuation
HASANTA_CODEPOINTS: Set[str] = {"\uA806", "\uA82C"}


def resolve_file_map(repo_root: pathlib.Path) -> Tuple[str, Dict[str, pathlib.Path]]:
    """
    Auto-detect repository layout:
      - Private SSOT (-db): data/<filename>
      - Public showcase:    schema/<track_1> and rendering/<track_2>
    """
    data_dir = repo_root / "data"
    if data_dir.is_dir():
        return "data/", {name: data_dir / name for name in EXPECTED_SCHEMAS}

    schema_dir = repo_root / "schema"
    rendering_dir = repo_root / "rendering"
    if schema_dir.is_dir() and rendering_dir.is_dir():
        file_map: Dict[str, pathlib.Path] = {}
        for name in TRACK_1_FILES:
            file_map[name] = schema_dir / name
        for name in TRACK_2_FILES:
            file_map[name] = rendering_dir / name
        return "schema/ + rendering/", file_map

    return "missing", {}


def validate_file_map(file_map: Dict[str, pathlib.Path]) -> Tuple[List[str], Dict[str, int]]:
    """Validate all 5 expected TSV files mapped by filename and return (errors, row_counts)."""
    errors: List[str] = []
    row_counts: Dict[str, int] = {}
    parsed_rows: Dict[str, List[Dict[str, str]]] = {}

    if not file_map:
        return ["Expected either data/ (private DB) or schema/ + rendering/ (public repo)."], row_counts

    for filename, expected_cols in EXPECTED_SCHEMAS.items():
        path = file_map.get(filename)
        if path is None or not path.is_file():
            errors.append(f"[{filename}] Missing file at expected path: {path}")
            continue

        try:
            raw = path.read_text(encoding="utf-8")
        except UnicodeDecodeError as exc:
            errors.append(f"[{filename}] Invalid UTF-8 encoding: {exc}")
            continue

        lines = raw.splitlines()
        if not lines:
            errors.append(f"[{filename}] File is empty; expected header row.")
            continue

        header = lines[0].split("\t")
        if header != expected_cols:
            errors.append(
                f"[{filename}] Header mismatch.\n"
                f"  expected ({len(expected_cols)}): {expected_cols}\n"
                f"  actual   ({len(header)}): {header}"
            )
            continue

        pk_col = PRIMARY_KEY_COL[filename]
        seen_ids: Set[str] = set()
        rows: List[Dict[str, str]] = []

        for line_num, line in enumerate(lines[1:], start=2):
            if not line.strip():
                errors.append(f"[{filename}:{line_num}] Blank line is not allowed.")
                continue

            cells = line.split("\t")
            if len(cells) != len(expected_cols):
                errors.append(
                    f"[{filename}:{line_num}] Column count mismatch "
                    f"(expected {len(expected_cols)}, got {len(cells)})."
                )
                continue

            row = dict(zip(expected_cols, cells))

            # Check filler tokens and embedded newlines/returns
            for col_name, value in row.items():
                if "\r" in value or "\n" in value:
                    errors.append(
                        f"[{filename}:{line_num}] Embedded newline in column '{col_name}'."
                    )
                if value.strip().lower() in FORBIDDEN_FILLERS:
                    errors.append(
                        f"[{filename}:{line_num}] Forbidden filler '{value}' in '{col_name}'. Use empty cell instead."
                    )

            # Enforce unique non-empty primary keys
            pk_val = row[pk_col].strip()
            if not pk_val:
                errors.append(f"[{filename}:{line_num}] Missing primary key '{pk_col}'.")
            elif pk_val in seen_ids:
                errors.append(f"[{filename}:{line_num}] Duplicate primary key '{pk_col}' = '{pk_val}'.")
            else:
                seen_ids.add(pk_val)

            rows.append(row)

        parsed_rows[filename] = rows
        row_counts[filename] = len(rows)

    # Cross-table & Track 1 domain checks (only when required tables parsed cleanly)
    source_ids: Set[str] = {
        r["source_id"].strip()
        for r in parsed_rows.get("nagri_punctuation_sources.tsv", [])
        if r["source_id"].strip()
    }

    for idx, row in enumerate(parsed_rows.get("nagri_affective_corpus.tsv", []), start=2):
        sid = row["source_id"].strip()
        if sid and sid not in source_ids:
            errors.append(
                f"[nagri_affective_corpus.tsv:{idx}] source_id '{sid}' not found in nagri_punctuation_sources.tsv."
            )

        status = row["validation_status"].strip()
        if status and status not in VALID_VALIDATION_STATUS:
            errors.append(
                f"[nagri_affective_corpus.tsv:{idx}] Invalid validation_status '{status}'. "
                f"Expected one of {sorted(VALID_VALIDATION_STATUS)}."
            )

        target_marks = row["target_marks"]
        for cp in HASANTA_CODEPOINTS:
            if cp in target_marks:
                errors.append(
                    f"[nagri_affective_corpus.tsv:{idx}] Hasanta U+{ord(cp):04X} is forbidden in Track 1 target_marks. "
                    "Track it inside syloti_rendering_cases.tsv instead."
                )

    return errors, row_counts


def validate_data_dir(data_dir: pathlib.Path) -> Tuple[List[str], Dict[str, int]]:
    """Backward-compatible helper for validating a flat data/ directory."""
    if not data_dir.is_dir():
        return [f"Missing data directory: {data_dir}"], {}
    return validate_file_map({name: data_dir / name for name in EXPECTED_SCHEMAS})


def main() -> int:
    """Auto-detect data/ (private DB) or schema/ + rendering/ (public repo) and validate."""
    repo_root = pathlib.Path(__file__).resolve().parent
    mode, file_map = resolve_file_map(repo_root)
    errors, counts = validate_file_map(file_map)

    if errors:
        print(f"VALIDATION FAILED ({mode}):")
        for err in errors:
            print(f"  - {err}")
        return 1

    summary = ", ".join(f"{name}: {count}" for name, count in counts.items())
    print(f"OK ({mode}) — {summary}")
    return 0


if __name__ == "__main__":
    sys.exit(main())