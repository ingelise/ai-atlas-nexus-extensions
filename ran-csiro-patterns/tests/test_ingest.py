"""Tests for CSIRO pattern ingestion."""

import os
import pytest
import yaml
from pathlib import Path


# Test fixtures
DATA_DIR = Path(__file__).parent.parent / "src" / "ran_csiro_patterns" / "data" / "patterns"


def _load_yaml(filepath: Path) -> dict:
    """Load YAML file."""
    with open(filepath) as f:
        return yaml.safe_load(f)


class TestPatternData:
    """Tests for pattern instance data quality."""

    def test_patterns_exist(self):
        """Verify pattern files were created."""
        pattern_files = list(DATA_DIR.glob("pattern-csiro-*.yaml"))
        assert len(pattern_files) > 0, "No pattern files found"

    def test_pattern_count(self):
        """Verify expected number of patterns (~50+)."""
        pattern_files = list(DATA_DIR.glob("pattern-csiro-*.yaml"))
        assert len(pattern_files) >= 50, f"Expected 50+ patterns, got {len(pattern_files)}"

    def test_taxonomy_exists(self):
        """Verify taxonomy file exists."""
        taxonomy_file = DATA_DIR / "_taxonomy.yaml"
        assert taxonomy_file.exists(), "Taxonomy file not found"

    def test_pattern_structure(self):
        """Verify each pattern has required fields."""
        pattern_files = list(DATA_DIR.glob("pattern-csiro-*.yaml"))
        assert len(pattern_files) > 0

        for pattern_file in pattern_files[:5]:  # Check first 5 patterns
            data = _load_yaml(pattern_file)
            assert "entries" in data
            assert len(data["entries"]) == 1

            entry = data["entries"][0]
            # Required fields
            assert "id" in entry, f"{pattern_file}: missing 'id'"
            assert "name" in entry, f"{pattern_file}: missing 'name'"
            assert "type" in entry, f"{pattern_file}: missing 'type'"
            assert entry["type"] == "RAIPattern", f"{pattern_file}: wrong type"
            assert "sourceUrl" in entry, f"{pattern_file}: missing 'sourceUrl'"

    def test_no_prose_in_metadata(self):
        """Verify no long prose descriptions are in pattern metadata."""
        pattern_files = list(DATA_DIR.glob("pattern-csiro-*.yaml"))

        for pattern_file in pattern_files:
            data = _load_yaml(pattern_file)
            entry = data["entries"][0]

            # Check that no single field is suspiciously long (indicates prose capture)
            for field, value in entry.items():
                if isinstance(value, str):
                    assert len(value) < 300, (
                        f"{pattern_file}:{field} has {len(value)} chars - "
                        f"may contain prose content: {value[:100]}"
                    )

    def test_pattern_file_sizes(self):
        """Verify pattern files are small (no prose content)."""
        pattern_files = list(DATA_DIR.glob("pattern-csiro-*.yaml"))

        for pattern_file in pattern_files:
            size_kb = pattern_file.stat().st_size / 1024
            assert size_kb < 2, (
                f"{pattern_file} is {size_kb:.2f} KB - suspiciously large, may contain prose"
            )

    def test_taxonomy_has_license(self):
        """Verify taxonomy documents the CC BY-NC-ND license."""
        taxonomy_file = DATA_DIR / "_taxonomy.yaml"
        data = _load_yaml(taxonomy_file)

        entry = data["entries"][0]
        assert "hasLicense" in entry
        assert "CC BY-NC-ND" in str(entry["hasLicense"])

    def test_taxonomy_has_metadata_note(self):
        """Verify taxonomy description explains metadata-only design."""
        taxonomy_file = DATA_DIR / "_taxonomy.yaml"
        data = _load_yaml(taxonomy_file)

        entry = data["entries"][0]
        assert "description" in entry
        desc = str(entry["description"]).lower()
        assert "metadata" in desc or "descriptions" in desc

    def test_pattern_type_valid_enum(self):
        """Verify pattern types are valid (governance, process, product)."""
        valid_types = {"governance", "process", "product"}
        pattern_files = list(DATA_DIR.glob("pattern-csiro-*.yaml"))

        patterns_with_type = 0
        for pattern_file in pattern_files:
            data = _load_yaml(pattern_file)
            entry = data["entries"][0]

            if "patternType" in entry:
                pattern_type = str(entry["patternType"]).lower()
                assert pattern_type in valid_types, (
                    f"{pattern_file}: invalid patternType '{pattern_type}'"
                )
                patterns_with_type += 1

        # Most patterns should have a type
        assert patterns_with_type > len(pattern_files) * 0.7, (
            f"Only {patterns_with_type}/{len(pattern_files)} patterns have patternType"
        )

    def test_patterns_have_source_urls(self):
        """Verify all patterns have canonical source URLs."""
        pattern_files = list(DATA_DIR.glob("pattern-csiro-*.yaml"))

        for pattern_file in pattern_files:
            data = _load_yaml(pattern_file)
            entry = data["entries"][0]

            assert "sourceUrl" in entry, f"{pattern_file}: missing sourceUrl"
            url = str(entry["sourceUrl"])
            assert "research.csiro.au" in url, f"{pattern_file}: sourceUrl not pointing to CSIRO"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
