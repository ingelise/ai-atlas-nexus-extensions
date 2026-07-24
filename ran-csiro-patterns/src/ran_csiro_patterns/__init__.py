"""
CSIRO Responsible AI Pattern Catalogue integration for AI Atlas Nexus
"""

__version__ = "0.1.0"

from .lib import (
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

__all__ = [
    "get_all_patterns",
    "get_pattern",
    "get_pattern_by_name",
    "get_patterns_by_type",
    "get_patterns_for_lifecycle_stage",
    "get_patterns_for_principle",
    "get_patterns_for_stakeholder",
    "get_patterns_for_risk",
    "get_catalogue_info",
]
