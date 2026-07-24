"""
Public API for CSIRO Responsible AI Pattern Catalogue queries.

Provides query methods to surface applicable RAI patterns based on:
- Pattern type (governance, process, product)
- Lifecycle phases
- Principles
- Stakeholders
- Associated risks
"""

import logging
from pathlib import Path
from typing import Dict, List, Optional
import yaml

logger = logging.getLogger(__name__)

# Default data directory
DATA_DIR = Path(__file__).parent / 'data' / 'patterns'


class PatternStore:
    """In-memory store of RAIPattern instances loaded from YAML."""

    def __init__(self, data_dir: Optional[Path] = None):
        """Initialize pattern store, loading from data_dir."""
        self.data_dir = data_dir or DATA_DIR
        self.patterns: Dict[str, dict] = {}
        self.taxonomy: Optional[dict] = None
        self._load_patterns()

    def _load_patterns(self):
        """Load all pattern YAML files into memory."""
        if not self.data_dir.exists():
            logger.warning(f"Pattern data directory not found: {self.data_dir}")
            return

        # Load taxonomy
        taxonomy_file = self.data_dir / '_taxonomy.yaml'
        if taxonomy_file.exists():
            with open(taxonomy_file) as f:
                data = yaml.safe_load(f)
                if data and 'entries' in data and len(data['entries']) > 0:
                    self.taxonomy = data['entries'][0]
                    logger.info(f"Loaded taxonomy: {self.taxonomy.get('name')}")

        # Load patterns
        pattern_count = 0
        for pattern_file in sorted(self.data_dir.glob('pattern-csiro-*.yaml')):
            try:
                with open(pattern_file) as f:
                    data = yaml.safe_load(f)
                    if data and 'entries' in data and len(data['entries']) > 0:
                        pattern = data['entries'][0]
                        pattern_id = pattern.get('id')
                        if pattern_id:
                            self.patterns[pattern_id] = pattern
                            pattern_count += 1
            except Exception as e:
                logger.warning(f"Failed to load {pattern_file}: {e}")

        logger.info(f"Loaded {pattern_count} patterns from {self.data_dir}")

    def get_all(self) -> List[dict]:
        """Return all RAIPattern instances."""
        return list(self.patterns.values())

    def get_by_id(self, pattern_id: str) -> Optional[dict]:
        """Return a single pattern by ID."""
        return self.patterns.get(pattern_id)

    def get_by_name(self, name: str) -> Optional[dict]:
        """Return a pattern by name (case-insensitive)."""
        name_lower = name.lower()
        for pattern in self.patterns.values():
            if pattern.get('name', '').lower() == name_lower:
                return pattern
        return None

    def get_by_type(self, pattern_type: str) -> List[dict]:
        """Return all patterns of a given type (governance/process/product)."""
        pattern_type_lower = pattern_type.lower()
        return [
            p
            for p in self.patterns.values()
            if p.get('patternType', '').lower() == pattern_type_lower
        ]

    def get_by_lifecycle_phase(self, phase: str) -> List[dict]:
        """Return patterns applicable to a given lifecycle phase."""
        phase_lower = phase.lower()
        matches = []
        for pattern in self.patterns.values():
            phases = pattern.get('appliesToLifecyclePhase')
            if not phases:
                continue
            # Handle both string and list formats
            if isinstance(phases, str):
                if phase_lower in phases.lower():
                    matches.append(pattern)
            elif isinstance(phases, list):
                if any(phase_lower in str(p).lower() for p in phases):
                    matches.append(pattern)
        return matches

    def get_by_principle(self, principle: str) -> List[dict]:
        """Return patterns with a given principle (case-insensitive substring match)."""
        principle_lower = principle.lower()
        matches = []
        for pattern in self.patterns.values():
            principles = pattern.get('hasPrinciple', [])
            if not isinstance(principles, list):
                principles = [principles]
            # Check if principle is substring of any listed principle (case-insensitive)
            if any(principle_lower in str(p).lower() for p in principles):
                matches.append(pattern)
        return matches

    def get_by_stakeholder(self, stakeholder: str) -> List[dict]:
        """Return patterns relevant to a given stakeholder."""
        stakeholder_lower = stakeholder.lower()
        matches = []
        for pattern in self.patterns.values():
            stakeholders = pattern.get('hasStakeholder', [])
            if not isinstance(stakeholders, list):
                stakeholders = [stakeholders]
            if any(stakeholder_lower in str(s).lower() for s in stakeholders):
                matches.append(pattern)
        return matches


# Global pattern store (lazy-loaded on first access)
_store: Optional[PatternStore] = None


def _get_store() -> PatternStore:
    """Get or create the global pattern store."""
    global _store
    if _store is None:
        _store = PatternStore()
    return _store


# Public API functions


def get_all_patterns() -> List[dict]:
    """Return all RAIPattern instances."""
    return _get_store().get_all()


def get_pattern(pattern_id: str) -> Optional[dict]:
    """
    Return a single RAIPattern by ID.

    Args:
        pattern_id: Pattern ID like 'pattern-csiro-rai-law-and-regulation'

    Returns:
        Pattern dict or None if not found
    """
    return _get_store().get_by_id(pattern_id)


def get_pattern_by_name(name: str) -> Optional[dict]:
    """
    Return a pattern by name (case-insensitive).

    Args:
        name: Pattern name like 'RAI Law and Regulation'

    Returns:
        Pattern dict or None if not found
    """
    return _get_store().get_by_name(name)


def get_patterns_by_type(pattern_type: str) -> List[dict]:
    """
    Return all patterns of a given type.

    Args:
        pattern_type: 'governance', 'process', or 'product'

    Returns:
        List of matching pattern dicts
    """
    return _get_store().get_by_type(pattern_type)


def get_patterns_for_lifecycle_stage(phase: str) -> List[dict]:
    """
    Return all patterns applicable to a given lifecycle phase.

    Args:
        phase: Lifecycle phase name (e.g., 'Requirements', 'Design', 'Implementation')

    Returns:
        List of matching pattern dicts
    """
    return _get_store().get_by_lifecycle_phase(phase)


def get_patterns_for_principle(principle: str) -> List[dict]:
    """
    Return all patterns with a given principle.

    Args:
        principle: Principle name (e.g., 'Fairness', 'Privacy protection and security')

    Returns:
        List of matching pattern dicts
    """
    return _get_store().get_by_principle(principle)


def get_patterns_for_stakeholder(stakeholder: str) -> List[dict]:
    """
    Return all patterns relevant to a given stakeholder.

    Args:
        stakeholder: Stakeholder name (e.g., 'AI developers', 'RAI governors')

    Returns:
        List of matching pattern dicts
    """
    return _get_store().get_by_stakeholder(stakeholder)


def get_catalogue_info() -> Optional[dict]:
    """
    Return metadata about the CSIRO Responsible AI Pattern Catalogue.

    Returns:
        Dict with catalogue info (name, version, license, URL) or None
    """
    store = _get_store()
    return store.taxonomy


# Convenience function for risk-based queries (placeholder for Phase 3)
def get_patterns_for_risk(risk_id: str) -> List[dict]:
    """
    Return patterns that mitigate a given risk.

    Note: This requires pattern→risk mappings which are curated in Phase 3.
    See src/ran_csiro_patterns/data/pattern_risk_mappings.csv.

    TODO: Implement after Phase 3 relation mapping is merged.
    """
    logger.info(f"get_patterns_for_risk({risk_id}): mappings not yet available in this phase")
    return []
