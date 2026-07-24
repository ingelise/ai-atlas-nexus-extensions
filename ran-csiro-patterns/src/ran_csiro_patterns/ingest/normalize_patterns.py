"""
Normalize fetched CSIRO pattern metadata into LinkML instance data YAML files.

This module converts metadata dicts into YAML instance files following the
AI Atlas Nexus data convention.
"""

import os
import yaml
from typing import Dict, List, Optional
from datetime import datetime
import logging

logger = logging.getLogger(__name__)


def _generate_id(pattern_name: str) -> str:
    """Generate a LinkML-friendly ID from pattern name."""
    # Convert to lowercase and replace spaces/hyphens with underscores
    safe_name = pattern_name.lower().replace(' ', '-').replace('_', '-')
    return f"pattern-csiro-{safe_name}"


def _normalize_metadata(metadata: Dict) -> Dict:
    """
    Normalize raw metadata into LinkML instance format.

    Converts metadata dict into a RAIPattern instance with proper type,
    id, name, description, and links to principles/stakeholders.
    """
    pattern_id = _generate_id(metadata.get('name', 'unknown'))

    instance = {
        'id': pattern_id,
        'name': metadata.get('name', ''),
        'type': 'RAIPattern',
        'sourceUrl': metadata.get('url', ''),
        'isDefinedByTaxonomy': 'csiro-rai-pattern-catalogue',
    }

    # Pattern type (governance, process, product)
    if 'pattern_type' in metadata:
        pattern_type = metadata['pattern_type'].lower()
        if any(t in pattern_type for t in ['governance', 'process', 'product']):
            # Extract the type keyword
            for t in ['governance', 'process', 'product']:
                if t in pattern_type:
                    instance['patternType'] = t
                    break

    # Lifecycle phases (map from text like "All stages" or "Requirements, Design, ...")
    if 'lifecycle_phase' in metadata:
        instance['appliesToLifecyclePhase'] = metadata['lifecycle_phase']

    # Principles (comma-separated list)
    if 'principles' in metadata:
        principles = [p.strip() for p in metadata['principles'].split(',')]
        if principles:
            instance['hasPrinciple'] = principles

    # Stakeholders (comma-separated list)
    if 'impacted_stakeholders' in metadata:
        stakeholders = [s.strip() for s in metadata['impacted_stakeholders'].split(',')]
        if stakeholders:
            instance['hasStakeholder'] = stakeholders

    # Related patterns (comma-separated list - will be resolved later)
    if 'related_patterns' in metadata:
        related = [p.strip() for p in metadata['related_patterns'].split(',')]
        if related:
            instance['relatedPattern'] = related

    # Target users (as documentation/reference)
    if 'target_users' in metadata:
        instance['targetUsers'] = metadata['target_users']

    # Objective
    if 'objective' in metadata:
        instance['objective'] = metadata['objective']

    # Mapping to regulations (for documentation)
    if 'mapping' in metadata:
        instance['regulatoryMapping'] = metadata['mapping']

    # Remove empty/None values
    return {k: v for k, v in instance.items() if v is not None and v != ''}


def normalize_all_patterns(all_metadata: List[Dict], output_dir: str) -> Dict[str, str]:
    """
    Normalize all patterns and write to individual YAML files.

    Args:
        all_metadata: List of metadata dicts from fetch_all_patterns()
        output_dir: Directory to write pattern YAML files to

    Returns:
        Dict mapping pattern IDs to their YAML file paths
    """
    os.makedirs(output_dir, exist_ok=True)

    file_mapping = {}

    for metadata in all_metadata:
        normalized = _normalize_metadata(metadata)
        pattern_id = normalized['id']

        # Create YAML instance entry
        instance_data = {
            'entries': [normalized]
        }

        # Write to file
        filename = f"{pattern_id}.yaml"
        filepath = os.path.join(output_dir, filename)

        with open(filepath, 'w') as f:
            yaml.dump(instance_data, f, default_flow_style=False, sort_keys=False)

        file_mapping[pattern_id] = filepath
        logger.info(f"Wrote pattern {pattern_id} to {filepath}")

    return file_mapping


def create_taxonomy_instance(output_dir: str) -> str:
    """
    Create a PatternTaxonomy instance representing the CSIRO catalogue.

    Returns path to the taxonomy YAML file.
    """
    taxonomy = {
        'id': 'csiro-rai-pattern-catalogue',
        'name': 'CSIRO Responsible AI Pattern Catalogue',
        'type': 'PatternTaxonomy',
        'version': '1.0.0',
        'url': 'https://research.csiro.au/ss/science/projects/responsible-ai-pattern-catalogue/',
        'hasLicense': 'CC BY-NC-ND 4.0',
        'description': (
            'A collection of ~50 Responsible AI governance, process, and product patterns '
            'from CSIRO, mapped to EU AI Act and ISO/IEC 42001. '
            'Metadata only; full descriptions available at source URL per CC BY-NC-ND 4.0 license.'
        ),
    }

    instance_data = {'entries': [taxonomy]}

    filepath = os.path.join(output_dir, '_taxonomy.yaml')
    with open(filepath, 'w') as f:
        yaml.dump(instance_data, f, default_flow_style=False, sort_keys=False)

    logger.info(f"Wrote taxonomy to {filepath}")
    return filepath


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)

    # Test with sample metadata
    sample = {
        'name': 'RAI Law and Regulation',
        'url': 'https://example.com/ai-regulation/',
        'pattern_type': 'Governance pattern',
        'principles': 'Fairness, Privacy protection and security',
        'impacted_stakeholders': 'AI producers, AI procurers',
        'lifecycle_phase': 'All stages',
    }

    normalized = _normalize_metadata(sample)
    print("Sample normalized pattern:")
    print(yaml.dump({'entries': [normalized]}, default_flow_style=False))
