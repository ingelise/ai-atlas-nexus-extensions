"""
Scraper for CSIRO Responsible AI Pattern Catalogue.

Fetches pattern metadata (name, type, level, principles, stakeholders, related patterns, URL)
from https://research.csiro.au/ss/science/projects/responsible-ai-pattern-catalogue/

IMPORTANT: Per CC BY-NC-ND 4.0 license, does NOT capture pattern descriptions,
problem statements, solutions, or consequences. Only structured metadata is stored.
"""

import re
import requests
from typing import Dict, List, Optional
from urllib.parse import urljoin
import logging

logger = logging.getLogger(__name__)

BASE_CATALOGUE_URL = "https://research.csiro.au/ss/science/projects/responsible-ai-pattern-catalogue/"
PATTERN_URL_PATTERN = r'/ss/science/projects/responsible-ai-pattern-catalogue/([a-z0-9\-]+)/'

# Metadata field patterns to extract (not prose)
# Structure: <strong>Label:</strong> value or <strong>Label:</strong><span>value</span>
METADATA_FIELDS = {
    'pattern_type': r'<strong>Type of pattern:\s*</strong>(?:<[^>]*>)*([^<\n]+)',
    'pattern_level': r'<strong>Pattern Level:\s*</strong>(?:<[^>]*>)*([^<\n]+)',
    'lifecycle_phase': r'<strong>(?:Lifecycle stages?|AI Lifecycle):\s*</strong>(?:<[^>]*>)*([^<\n]+)',
    'principles': r'<strong>Relevant AI ethics principles:\s*</strong>(?:<[^>]*>)*([^<]+?)(?=</p>)',
    'target_users': r'<strong>Target users:\s*</strong>(?:<[^>]*>)*([^<\n]+)',
    'impacted_stakeholders': r'<strong>Impacted stakeholders:\s*</strong>(?:<[^>]*>)*([^<\n]+)',
    'related_patterns': r'<strong>Related patterns:\s*</strong>(?:<[^>]*>)*([^<\n]+)',
    'objective': r'<strong>Type of objective:\s*</strong>(?:<[^>]*>)*([^<\n]+)',
    'mapping': r'<strong>Mapping to AI regulations/standards:\s*</strong>(?:<[^>]*>)*([^<\n]+)',
}

# Boundaries to avoid prose capture
PROSE_SECTIONS = ['Problem', 'Solution', 'Consequences', 'Implementation', 'Known Uses', 'Forces']


def _extract_metadata_fields(html: str, pattern_name: str) -> Dict[str, Optional[str]]:
    """Extract structured metadata fields from pattern HTML."""
    metadata = {'name': pattern_name, 'url': None}

    for field, pattern in METADATA_FIELDS.items():
        match = re.search(pattern, html, re.IGNORECASE | re.DOTALL)
        if match:
            value = match.group(1).strip()
            # Clean up HTML tags within the value
            value = re.sub(r'<[^>]+>', '', value)
            # Normalize whitespace
            value = re.sub(r'\s+', ' ', value)
            if value and len(value) < 500:  # Guardrail: metadata should be reasonably short
                metadata[field] = value
                if field not in metadata or not metadata[field]:
                    metadata[field] = value

    return metadata


def _check_prose_capture(html: str) -> List[str]:
    """
    Guardrail check: warn if we're capturing prose sections.
    Returns list of prose sections detected.
    """
    detected = []
    for section in PROSE_SECTIONS:
        if re.search(rf'\b{section}\b', html, re.IGNORECASE):
            detected.append(section)
    return detected


def fetch_pattern_list() -> List[str]:
    """
    Fetch the main catalogue page and extract all pattern slugs.
    Returns list of pattern name slugs (e.g., 'ai-regulation', 'fairness-measurement').
    """
    try:
        resp = requests.get(BASE_CATALOGUE_URL, timeout=10)
        resp.raise_for_status()
    except requests.RequestException as e:
        logger.error(f"Failed to fetch catalogue index: {e}")
        return []

    # Extract pattern URLs
    patterns = re.findall(PATTERN_URL_PATTERN, resp.text)
    # Remove duplicates and sort
    patterns = sorted(set(patterns))
    logger.info(f"Found {len(patterns)} patterns in catalogue index")
    return patterns


def fetch_pattern_metadata(pattern_slug: str) -> Optional[Dict]:
    """
    Fetch and extract metadata for a single pattern.

    Returns dict with keys: name, url, pattern_type, principles,
    target_users, impacted_stakeholders, related_patterns, lifecycle_phase, etc.
    Returns None if fetch fails.
    """
    url = urljoin(BASE_CATALOGUE_URL, pattern_slug + '/')
    try:
        resp = requests.get(url, timeout=10)
        resp.raise_for_status()
    except requests.RequestException as e:
        logger.error(f"Failed to fetch pattern {pattern_slug}: {e}")
        return None

    # Extract title from h1 or page title
    title_match = re.search(r'<h1[^>]*>([^<]+)</h1>', resp.text)
    pattern_name = title_match.group(1).strip() if title_match else pattern_slug

    # Extract metadata
    metadata = _extract_metadata_fields(resp.text, pattern_name)
    metadata['url'] = url

    # Guardrail: verify metadata fields are short (not full descriptions)
    long_fields = [f for f, v in metadata.items() if isinstance(v, str) and len(v) > 300]
    if long_fields:
        logger.warning(
            f"Pattern {pattern_slug} has potentially long fields {long_fields}: "
            f"verify these are metadata, not prose"
        )

    # Guardrail: check for prose sections we shouldn't be capturing
    prose_detected = _check_prose_capture(resp.text)
    if prose_detected:
        logger.info(
            f"Pattern {pattern_slug} contains sections {prose_detected} - "
            f"metadata extraction avoids capturing them"
        )

    return metadata


def fetch_all_patterns() -> List[Dict]:
    """
    Fetch metadata for all patterns in the catalogue.
    Returns list of dicts, each with pattern metadata.
    """
    patterns = fetch_pattern_list()
    if not patterns:
        logger.error("No patterns found in catalogue")
        return []

    all_metadata = []
    for i, slug in enumerate(patterns, 1):
        logger.info(f"Fetching pattern {i}/{len(patterns)}: {slug}")
        metadata = fetch_pattern_metadata(slug)
        if metadata:
            all_metadata.append(metadata)

    logger.info(f"Successfully fetched metadata for {len(all_metadata)} patterns")
    return all_metadata


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    patterns = fetch_all_patterns()
    for p in patterns[:5]:
        print(p)
    print(f"\nTotal: {len(patterns)} patterns")
