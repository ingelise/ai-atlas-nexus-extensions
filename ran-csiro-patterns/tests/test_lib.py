"""Tests for the public CSIRO patterns library API."""

import pytest
from ran_csiro_patterns import (
    get_all_patterns,
    get_pattern,
    get_pattern_by_name,
    get_patterns_by_type,
    get_patterns_for_lifecycle_stage,
    get_patterns_for_principle,
    get_patterns_for_stakeholder,
    get_patterns_for_risk,
    get_catalogue_info,
)


class TestLibraryAPI:
    """Tests for public API methods."""

    def test_get_all_patterns(self):
        """Test get_all_patterns returns list of dicts."""
        patterns = get_all_patterns()
        assert isinstance(patterns, list)
        assert len(patterns) >= 50
        assert all(isinstance(p, dict) for p in patterns)

    def test_pattern_structure(self):
        """Test patterns have required fields."""
        patterns = get_all_patterns()
        for pattern in patterns[:5]:
            assert 'id' in pattern
            assert 'name' in pattern
            assert 'type' in pattern
            assert pattern['type'] == 'RAIPattern'
            assert 'sourceUrl' in pattern

    def test_get_pattern_by_id(self):
        """Test get_pattern retrieves by ID."""
        patterns = get_all_patterns()
        pattern_id = patterns[0]['id']

        pattern = get_pattern(pattern_id)
        assert pattern is not None
        assert pattern['id'] == pattern_id

    def test_get_pattern_not_found(self):
        """Test get_pattern returns None for unknown ID."""
        pattern = get_pattern('pattern-csiro-nonexistent')
        assert pattern is None

    def test_get_pattern_by_name(self):
        """Test get_pattern_by_name retrieves by name."""
        all_patterns = get_all_patterns()
        if not all_patterns:
            pytest.skip("No patterns available")

        name = all_patterns[0]['name']
        pattern = get_pattern_by_name(name)
        assert pattern is not None
        assert pattern['name'] == name

    def test_get_pattern_by_name_case_insensitive(self):
        """Test get_pattern_by_name is case-insensitive."""
        all_patterns = get_all_patterns()
        if not all_patterns:
            pytest.skip("No patterns available")

        name = all_patterns[0]['name']
        pattern = get_pattern_by_name(name.upper())
        assert pattern is not None

    def test_get_patterns_by_type(self):
        """Test get_patterns_by_type filters correctly."""
        governance_patterns = get_patterns_by_type('governance')
        assert isinstance(governance_patterns, list)
        assert len(governance_patterns) > 0
        assert all(p.get('patternType', '').lower() == 'governance' for p in governance_patterns)

    def test_get_patterns_by_type_valid_types(self):
        """Test get_patterns_by_type with all valid types."""
        valid_types = ['governance', 'process', 'product']
        for pattern_type in valid_types:
            patterns = get_patterns_by_type(pattern_type)
            assert isinstance(patterns, list)

    def test_get_patterns_for_lifecycle_stage(self):
        """Test get_patterns_for_lifecycle_stage returns patterns."""
        # Most patterns apply to "All stages"
        patterns = get_patterns_for_lifecycle_stage('All')
        assert isinstance(patterns, list)
        assert len(patterns) > 0

    def test_get_patterns_for_principle(self):
        """Test get_patterns_for_principle matches on principles."""
        # Find a common principle
        all_patterns = get_all_patterns()
        principles = set()
        for p in all_patterns:
            if 'hasPrinciple' in p:
                for principle in p.get('hasPrinciple', []):
                    principles.add(principle)

        if not principles:
            pytest.skip("No principles found in patterns")

        principle = list(principles)[0]
        patterns = get_patterns_for_principle(principle)
        assert isinstance(patterns, list)
        assert len(patterns) > 0
        # Verify the principle matches (case-insensitive substring match)
        principle_lower = principle.lower()
        for p in patterns:
            pattern_principles = p.get('hasPrinciple', [])
            assert any(principle_lower in str(pp).lower() for pp in pattern_principles)

    def test_get_patterns_for_stakeholder(self):
        """Test get_patterns_for_stakeholder matches on stakeholders."""
        # Find a common stakeholder
        all_patterns = get_all_patterns()
        stakeholders = set()
        for p in all_patterns:
            if 'hasStakeholder' in p:
                for stakeholder in p.get('hasStakeholder', []):
                    stakeholders.add(stakeholder)

        if not stakeholders:
            pytest.skip("No stakeholders found in patterns")

        stakeholder = list(stakeholders)[0]
        patterns = get_patterns_for_stakeholder(stakeholder)
        assert isinstance(patterns, list)

    def test_get_patterns_for_risk_not_yet_implemented(self):
        """Test get_patterns_for_risk placeholder."""
        patterns = get_patterns_for_risk('some-risk')
        assert isinstance(patterns, list)
        # Currently placeholder, returns empty
        assert len(patterns) == 0

    def test_get_catalogue_info(self):
        """Test get_catalogue_info returns taxonomy info."""
        info = get_catalogue_info()
        assert info is not None
        assert 'name' in info
        assert 'CSIRO' in info['name']
        assert 'CC BY-NC-ND' in info.get('hasLicense', '')

    def test_api_consistency(self):
        """Test API returns consistent data across calls."""
        patterns1 = get_all_patterns()
        patterns2 = get_all_patterns()
        assert len(patterns1) == len(patterns2)
        assert patterns1[0]['id'] == patterns2[0]['id']


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
