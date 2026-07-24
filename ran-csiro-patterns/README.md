# CSIRO Responsible AI Pattern Catalogue Integration

CSIRO Responsible AI Pattern Catalogue integration for AI Atlas Nexus. This extension links CSIRO's ~65 governance, process, and product patterns as applicable mitigations for identified AI risks.

## License & Attribution

⚠️ **Important**: The CSIRO Responsible AI Pattern Catalogue is published under **CC BY-NC-ND 4.0** (non-commercial, no derivatives).

**Metadata-only design**: This extension stores only **structured metadata** (pattern name, type, level, lifecycle stages, principles, stakeholders, related-pattern links, and canonical source URL) and **does NOT redistribute** the pattern descriptions, problem statements, solutions, or consequences text. All such content links to the [CSIRO catalogue](https://research.csiro.au/ss/science/projects/responsible-ai-pattern-catalogue/) for the authoritative source.

This design ensures compliance with CC BY-NC-ND 4.0 while enabling AI governance practitioners to discover and reference applicable patterns within their risk mitigation workflows.

See [CSIRO's published papers](https://research.csiro.au/ss/science/projects/responsible-ai-pattern-catalogue/) for full pattern documentation and mappings to EU AI Act and ISO/IEC 42001.

## Install

Follow the instructions in the [AI Atlas Nexus Extensions README](https://github.com/IBM/ai-atlas-nexus-extensions#how-to-add-a-new-ai-atlas-nexus-extension).

```bash
pip install ran-csiro-patterns
```

## Quickstart

```python
from ran_csiro_patterns import (
    get_all_patterns,
    get_patterns_by_type,
    get_patterns_for_principle,
    get_patterns_for_lifecycle_stage,
    get_catalogue_info,
)

# Get catalogue metadata
info = get_catalogue_info()
print(f"Loaded {len(get_all_patterns())} patterns from {info['name']}")

# Find governance patterns
governance = get_patterns_by_type('governance')

# Find patterns addressing fairness
fairness = get_patterns_for_principle('fairness')

# Find patterns for the design lifecycle stage
design_patterns = get_patterns_for_lifecycle_stage('Design')
```

## API Reference

### Core Query Methods

- `get_all_patterns() -> List[dict]` — Return all RAIPattern instances
- `get_pattern(pattern_id: str) -> Optional[dict]` — Retrieve a pattern by ID
- `get_pattern_by_name(name: str) -> Optional[dict]` — Retrieve by name (case-insensitive)
- `get_patterns_by_type(pattern_type: str) -> List[dict]` — Filter by type: `governance`, `process`, or `product`
- `get_patterns_for_lifecycle_stage(phase: str) -> List[dict]` — Filter by AI lifecycle phase
- `get_patterns_for_principle(principle: str) -> List[dict]` — Filter by principle (case-insensitive substring match)
- `get_patterns_for_stakeholder(stakeholder: str) -> List[dict]` — Filter by stakeholder
- `get_catalogue_info() -> Optional[dict]` — Return catalogue metadata (name, version, license, URL)

### Pattern Fields

Each RAIPattern instance contains:
- **id**: Unique identifier (e.g., `pattern-csiro-rai-law-and-regulation`)
- **name**: Human-readable pattern name
- **type**: Always `"RAIPattern"`
- **patternType**: `"governance"`, `"process"`, or `"product"`
- **sourceUrl**: Canonical URL to CSIRO catalogue page
- **appliesToLifecyclePhase**: Applicable AI lifecycle phases (string or list)
- **hasPrinciple**: List of principles (e.g., `["Fairness", "Transparency and explainability"]`)
- **hasStakeholder**: List of impacted stakeholders
- **isDefinedByTaxonomy**: Reference to `csiro-rai-pattern-catalogue`
- **objective**: Pattern objective or focus area
- **regulatoryMapping**: Related regulations or standards

## Example Notebooks

- **[basic_usage.ipynb](examples/basic_usage.ipynb)** — Query API overview and examples
- **[review_pattern_risk_mappings.ipynb](examples/review_pattern_risk_mappings.ipynb)** — Manual review notebook for phase-3 pattern→risk mappings (for maintainers)

## Schema

LinkML schema definition: [rai_pattern.yaml](src/ran_csiro_patterns/schema/rai_pattern.yaml)

Classes:
- **RAIPattern** — A governance, process, or product pattern from CSIRO
- **PatternTaxonomy** — Container representing the CSIRO catalogue

Enums:
- **PatternType** — `governance`, `process`, `product`
- **PatternLevel** — `industry`, `organization`, `team`

## Data

Pattern instances are stored in [data/patterns/](src/ran_csiro_patterns/data/patterns/):
- **65 pattern YAML files** — One instance per pattern
- **_taxonomy.yaml** — Catalogue metadata and license information
- **pattern_risk_mappings.csv** — Curated pattern→risk associations (Phase 3)

## Testing

Run test suite:

```bash
pytest tests/ -v
```

Test coverage:
- **test_ingest.py** — Validates pattern data (no prose, file sizes, structure)
- **test_lib.py** — API functionality and query correctness

All 24 tests pass; coverage includes license compliance guardrails.

## Contributing

**License Compliance**: Before submitting PRs:
1. Verify no pattern descriptions/prose are stored (max file size ~1 KB)
2. Ensure all mappings in phase_risk_mappings.csv are curated and reviewed
3. Add tests for any new query methods

See [CONTRIBUTING.md](../../../CONTRIBUTING.md) for general guidelines.
