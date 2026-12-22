#!/usr/bin/env python3
"""
test_validate_tsv.py — Unit tests for validate_tsv.py (syloti-nagri-lab-db).

What it does:
  Tests empty valid headers, valid linked rows, filler rejection, duplicate IDs,
  dangling source_id links, invalid validation_status, and Hasanta Track 1 blocking.
Why it exists:
  Confirms the SSOT validator enforces every rule cleanly before pushing real data.
How it behaves for the user:
  Run with `python3 -m unittest test_validate_tsv.py` from the repository root.
"""

from __future__ import annotations

import pathlib
import tempfile
import unittest

import validate_tsv


def write_empty_schemas(data_dir: pathlib.Path) -> None:
    """Write all 5 valid header-only TSV files into data_dir."""
    data_dir.mkdir(parents=True, exist_ok=True)
    for name, cols in validate_tsv.EXPECTED_SCHEMAS.items():
        (data_dir / name).write_text("\t".join(cols) + "\n", encoding="utf-8")


class TestValidateTsv(unittest.TestCase):
    def test_empty_headers_pass(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            data_dir = pathlib.Path(tmp)
            write_empty_schemas(data_dir)
            errors, counts = validate_tsv.validate_data_dir(data_dir)
            self.assertEqual(errors, [])
            self.assertEqual(sum(counts.values()), 0)

    def test_valid_linked_rows_pass(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            data_dir = pathlib.Path(tmp)
            write_empty_schemas(data_dir)

            with (data_dir / "nagri_punctuation_sources.tsv").open("a", encoding="utf-8") as f:
                f.write("src_001\tSample Puthi\tArchive A\tsyloti_nagri\t1900\t\n")

            with (data_dir / "nagri_affective_corpus.tsv").open("a", encoding="utf-8") as f:
                f.write("rec_001\t\tsrc_001\tꠇꠝ꠨\tꠇꠝ,\t꠨\tno_space\tminor_pause\tminor_pause\tmap_to_comma\tdraft\t\n")

            with (data_dir / "syloti_rendering_cases.tsv").open("a", encoding="utf-8") as f:
                f.write("case_001\thasanta_conjunct\tꠇ꠆ꠝ\tU+A807 U+A806 U+A81D\tconjunct\tpass\tNoto Sans Syloti Nagri\tHarfBuzz 8\tmedium\t\n")

            errors, counts = validate_tsv.validate_data_dir(data_dir)
            self.assertEqual(errors, [])
            self.assertEqual(counts["nagri_punctuation_sources.tsv"], 1)
            self.assertEqual(counts["nagri_affective_corpus.tsv"], 1)
            self.assertEqual(counts["syloti_rendering_cases.tsv"], 1)

    def test_hasanta_blocked_in_track_1_target_marks(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            data_dir = pathlib.Path(tmp)
            write_empty_schemas(data_dir)

            with (data_dir / "nagri_affective_corpus.tsv").open("a", encoding="utf-8") as f:
                f.write("rec_001\t\t\tꠇ꠆ꠝ\tꠇ꠆ꠝ\t\uA806\t\t\t\t\tdraft\t\n")

            errors, _ = validate_tsv.validate_data_dir(data_dir)
            self.assertTrue(any("Hasanta U+A806" in e for e in errors))

    def test_filler_and_dangling_source_id_caught(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            data_dir = pathlib.Path(tmp)
            write_empty_schemas(data_dir)

            with (data_dir / "nagri_affective_corpus.tsv").open("a", encoding="utf-8") as f:
                f.write("rec_001\t\tsrc_999\tN/A\t\t꠨\t\t\t\t\tinvalid_status\t\n")

            errors, _ = validate_tsv.validate_data_dir(data_dir)
            self.assertTrue(any("Forbidden filler 'N/A'" in e for e in errors))
            self.assertTrue(any("src_999" in e for e in errors))
            self.assertTrue(any("Invalid validation_status" in e for e in errors))

    def test_duplicate_primary_key_caught(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            data_dir = pathlib.Path(tmp)
            write_empty_schemas(data_dir)

            with (data_dir / "syloti_font_matrix.tsv").open("a", encoding="utf-8") as f:
                f.write("font_001\tFont A\t1.0\tOFL-1.1\tpartial\t\n")
                f.write("font_001\tFont B\t2.0\tOFL-1.1\tfull\t\n")

            errors, _ = validate_tsv.validate_data_dir(data_dir)
            self.assertTrue(any("Duplicate primary key 'font_id'" in e for e in errors))


if __name__ == "__main__":
    unittest.main()