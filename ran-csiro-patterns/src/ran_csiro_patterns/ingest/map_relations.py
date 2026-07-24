"""
Mapping script: link RAIPatterns to existing Atlas Nexus risks and controls.

This implements Phase 3 of the CSIRO patterns integration:
1. Principle-based matching: patterns with shared principles link to risks with those principles
2. Manual CSV mapping: curated EU AI Act → Risk mappings for high-confidence edges
3. Confidence annotations: all edges marked with confidence level for review

The curated mappings in pattern_risk_mappings.csv should be reviewed before merging.
See examples/review_pattern_risk_mappings.ipynb for a manual review notebook.
"""

import csv
from pathlib import Path
from typing import Dict, List, Optional
import logging

logger = logging.getLogger(__name__)

# Note: This module is a placeholder for Phase 3 relation mapping.
# It will be implemented after Phase 2 data acquisition is approved.


def load_pattern_risk_mappings(csv_path: str) -> List[Dict]:
    """
    Load curated pattern→risk mappings from CSV.

    CSV format:
        pattern_id,pattern_name,mapping_basis,confidence_level,notes

    Returns list of mapping dicts with fields: pattern_id, confidence_level, notes
    """
    mappings = []
    with open(csv_path) as f:
        reader = csv.DictReader(f)
        for row in reader:
            mappings.append(
                {
                    'pattern_id': row['pattern_id'],
                    'pattern_name': row['pattern_name'],
                    'mapping_basis': row['mapping_basis'],
                    'confidence': row['confidence_level'].lower(),
                    'notes': row['notes'],
                }
            )
    return mappings


def generate_principle_based_mappings(
    patterns_dir: str, risks_dir: Optional[str] = None
) -> List[Dict]:
    """
    Generate principle-based pattern→risk mappings.

    Matches patterns with risks that share principles.
    Returns list of (pattern_id, risk_id, confidence='low') tuples.

    TODO: Implement after core Atlas Nexus data loading is set up.
    """
    logger.info("Principle-based mapping: TODO - requires risk data loading")
    return []


def generate_review_notebook_template(output_path: str):
    """
    Generate a Jupyter notebook template for manual review of pattern→risk mappings.

    Reviewers will use this to verify auto-derived edges before merging.
    """
    notebook = {
        'cells': [
            {
                'cell_type': 'markdown',
                'metadata': {},
                'source': [
                    '# Pattern→Risk Mapping Review\n',
                    '\n',
                    'This notebook reviews auto-derived pattern→risk mappings before merging.\n',
                    '## Instructions\n',
                    '\n',
                    '1. For each pattern below, verify the suggested risk mappings\n',
                    '2. Confidence levels indicate certainty (low/medium/high)\n',
                    '3. Add notes in the "Verified" column\n',
                    '4. Mark rows for inclusion/exclusion\n',
                ],
            },
            {
                'cell_type': 'code',
                'execution_count': None,
                'metadata': {},
                'outputs': [],
                'source': [
                    'import pandas as pd\n',
                    'import yaml\n',
                    'from pathlib import Path\n',
                    '\n',
                    '# Load mappings CSV\n',
                    'mappings_df = pd.read_csv("../src/ran_csiro_patterns/data/pattern_risk_mappings.csv")\n',
                    'print(f"Total mappings to review: {len(mappings_df)}")\n',
                    'print(mappings_df.head(10))\n',
                ],
            },
            {
                'cell_type': 'markdown',
                'metadata': {},
                'source': [
                    '## Review Table\n',
                    '\n',
                    '**Edit the "Include" column below:**\n',
                    '- `1` = Include mapping in data (verified)\n',
                    '- `0` = Exclude mapping (rejected)\n',
                    '- Add notes in "ReviewNotes" column\n',
                ],
            },
            {
                'cell_type': 'code',
                'execution_count': None,
                'metadata': {},
                'outputs': [],
                'source': [
                    'mappings_df["Include"] = 1  # Default to include\n',
                    'mappings_df["ReviewNotes"] = ""\n',
                    'mappings_df\n',
                ],
            },
            {
                'cell_type': 'markdown',
                'metadata': {},
                'source': ['## Export Approved Mappings\n'],
            },
            {
                'cell_type': 'code',
                'execution_count': None,
                'metadata': {},
                'outputs': [],
                'source': [
                    'approved = mappings_df[mappings_df["Include"] == 1]\n',
                    'print(f"Approved: {len(approved)} mappings")\n',
                    'print(f"Rejected: {len(mappings_df) - len(approved)} mappings")\n',
                    '\n',
                    '# Save approved mappings\n',
                    'approved.to_csv("pattern_risk_mappings_approved.csv", index=False)\n',
                    'print("✅ Approved mappings saved to pattern_risk_mappings_approved.csv")\n',
                ],
            },
        ],
        'metadata': {
            'kernelspec': {
                'display_name': 'Python 3',
                'language': 'python',
                'name': 'python3',
            },
            'language_info': {
                'name': 'python',
                'version': '3.11.0',
            },
        },
        'nbformat': 4,
        'nbformat_minor': 4,
    }

    import json

    with open(output_path, 'w') as f:
        json.dump(notebook, f, indent=2)

    logger.info(f"Generated review notebook: {output_path}")


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)

    # Test: load mappings
    mappings_csv = Path(__file__).parent.parent / 'data' / 'pattern_risk_mappings.csv'
    if mappings_csv.exists():
        mappings = load_pattern_risk_mappings(str(mappings_csv))
        print(f"Loaded {len(mappings)} curated mappings")
        for m in mappings[:3]:
            print(f"  {m['pattern_name']}: {m['mapping_basis']} ({m['confidence']})")

        # Generate review notebook
        notebook_path = Path(__file__).parent.parent.parent / 'examples' / 'review_pattern_risk_mappings.ipynb'
        notebook_path.parent.mkdir(exist_ok=True)
        generate_review_notebook_template(str(notebook_path))
