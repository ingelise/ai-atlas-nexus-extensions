#!/usr/bin/env python
"""
Main ingestion script: fetch all CSIRO patterns and normalize to instance data.

Usage:
    python -m ran_csiro_patterns.ingest.ingest [output_dir]

Default output_dir: ../data/patterns/
"""

import logging
import sys
import os
from pathlib import Path

from .fetch_patterns import fetch_all_patterns
from .normalize_patterns import normalize_all_patterns, create_taxonomy_instance

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def main(output_dir: str = None):
    """Orchestrate pattern fetching and normalization."""
    if output_dir is None:
        # Default to data/patterns/ relative to this file
        output_dir = os.path.join(os.path.dirname(__file__), '..', 'data', 'patterns')

    output_dir = Path(output_dir).resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info(f"Starting CSIRO pattern ingestion to {output_dir}")

    # Step 1: Fetch all patterns from CSIRO website
    logger.info("Step 1: Fetching patterns from CSIRO catalogue...")
    all_metadata = fetch_all_patterns()

    if not all_metadata:
        logger.error("No patterns fetched. Aborting.")
        return 1

    logger.info(f"Successfully fetched {len(all_metadata)} patterns")

    # Step 2: Normalize to instance data YAML files
    logger.info("Step 2: Normalizing patterns to YAML instance data...")
    file_mapping = normalize_all_patterns(all_metadata, str(output_dir))
    logger.info(f"Wrote {len(file_mapping)} pattern instance files")

    # Step 3: Create taxonomy instance
    logger.info("Step 3: Creating pattern taxonomy instance...")
    taxonomy_path = create_taxonomy_instance(str(output_dir))
    logger.info(f"Taxonomy written to {taxonomy_path}")

    # Step 4: Validation checks
    logger.info("Step 4: Running validation checks...")

    # Check that no pattern files are suspiciously large (indicate prose capture)
    large_files = []
    for filepath in (output_dir).glob('*.yaml'):
        size_kb = filepath.stat().st_size / 1024
        if size_kb > 10:  # More than 10KB suggests prose capture
            large_files.append((filepath.name, size_kb))

    if large_files:
        logger.warning(f"Large pattern files (>10KB) detected - may contain prose:")
        for name, size in sorted(large_files):
            logger.warning(f"  {name}: {size:.1f} KB")
    else:
        logger.info("✅ No suspiciously large pattern files detected")

    # Check that we have patterns
    pattern_files = list(output_dir.glob('pattern-csiro-*.yaml'))
    logger.info(f"✅ {len(pattern_files)} pattern instance files created")

    logger.info("Ingestion complete!")
    return 0


if __name__ == '__main__':
    output_dir = sys.argv[1] if len(sys.argv) > 1 else None
    sys.exit(main(output_dir))
