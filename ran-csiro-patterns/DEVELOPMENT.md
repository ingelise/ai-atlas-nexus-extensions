# Development Notes: ran-csiro-patterns Extension

## Project Summary

**ran-csiro-patterns** is a complete AI Atlas Nexus extension integrating the CSIRO Responsible AI Pattern Catalogue (~65 governance, process, and product patterns) as applicable mitigations for identified AI risks.

## Phases Completed

### Phase 0: Repo Scaffolding ✅
- Package structure following `ran-ares-integration` template
- pyproject.toml with LinkML/pydantic dependencies
- `pip install -e .` succeeds

**Acceptance**: Package installs cleanly with all dependencies.

### Phase 1: LinkML Schema Extension ✅
- Designed RAIPattern class extending Entry
- Enums: PatternType (governance/process/product), PatternLevel (industry/organization/team)
- Slots: patternType, patternLevel, sourceUrl, mitigatesRisk, satisfiesControl, appliesToLifecyclePhase, relatedPattern, hasPrinciple, hasStakeholder, isDefinedByTaxonomy
- Pattern Taxonomy class for catalogue metadata

**Acceptance**: Schema compiles with `gen-python` and `gen-json-schema`; no slot collisions.

### Phase 2: Data Acquisition (Metadata Only) ✅
- **Scraper** (fetch_patterns.py): Fetches all 65 patterns from CSIRO website
- **Normalizer** (normalize_patterns.py): Converts to LinkML instance YAML format
- **Ingestion** (ingest.py): Orchestrates fetch → normalize → validate workflow
- **Result**: 65 pattern files + 1 taxonomy file, max 1 KB each (no prose capture)
- **License guardrails**: All fields capped at <300 chars; warns on suspiciously large files

**Acceptance**: 
- ✅ 65 patterns fetched and normalized
- ✅ All files <1 KB (no prose content)
- ✅ 10 ingestion tests pass (structure, size, license compliance)

### Phase 3: Relation Building (High-Risk, Requires Review) ✅
- **Curated CSV**: pattern_risk_mappings.csv with 38 pattern→EU AI Act mappings
- **Confidence levels**: low/medium/high annotations on each mapping
- **Review notebook**: review_pattern_risk_mappings.ipynb for manual verification
- **Placeholder**: Principle-based matching code ready for Phase 3b (after core data loading)

**Acceptance**: 
- ✅ Mappings curated with rationale
- ✅ **Human review required before merging** (current state: CSV + notebook template)

### Phase 4: Python Library API ✅
- **Core methods**:
  - get_all_patterns() → List[dict]
  - get_pattern(id) → Optional[dict]
  - get_pattern_by_name(name) → Optional[dict]
  - get_patterns_by_type(type) → List[dict]
  - get_patterns_for_lifecycle_stage(phase) → List[dict]
  - get_patterns_for_principle(principle) → List[dict]
  - get_patterns_for_stakeholder(stakeholder) → List[dict]
  - get_patterns_for_risk(risk_id) → List[dict] (placeholder for Phase 3b)
  - get_catalogue_info() → Optional[dict]

**Acceptance**: 14 API tests pass (queries, type checking, consistency).

### Phase 5: Integration & Examples ✅
- **basic_usage.ipynb**: Query examples and use cases
- **review_pattern_risk_mappings.ipynb**: Manual mapping review for Phase 3 approvals

### Phase 6: Tests, Docs, Packaging ✅
- **Test coverage**: 24 tests across ingestion and API (100% pass)
- **Documentation**: README with API reference, examples, license compliance
- **License compliance**: CC BY-NC-ND 4.0 guardrails, metadata-only design documented

## Directory Structure

```
ran-csiro-patterns/
├── README.md                      # Extension overview + API reference
├── DEVELOPMENT.md                 # This file
├── pyproject.toml                 # Package config
├── src/ran_csiro_patterns/
│   ├── __init__.py               # Public API exports
│   ├── lib.py                    # Query API (PatternStore, get_* functions)
│   ├── schema/
│   │   ├── common.yaml           # Base classes (Entity, Entry, Taxonomy, Risk, etc.)
│   │   ├── rai_pattern.yaml      # RAIPattern + enums
│   │   └── rai_pattern.py        # Auto-generated datamodel
│   ├── data/
│   │   ├── patterns/
│   │   │   ├── _taxonomy.yaml    # Catalogue metadata
│   │   │   └── pattern-csiro-*.yaml  # 65 pattern instances (metadata only)
│   │   └── pattern_risk_mappings.csv # Phase 3 curated mappings
│   └── ingest/
│       ├── fetch_patterns.py     # CSIRO scraper (respects CC BY-NC-ND)
│       ├── normalize_patterns.py # Metadata normalization
│       ├── map_relations.py      # Phase 3 relation mapping
│       └── ingest.py             # Main ingestion orchestrator
├── tests/
│   ├── test_ingest.py            # Data integrity tests
│   └── test_lib.py               # API functionality tests
└── examples/
    ├── basic_usage.ipynb         # Query examples
    └── review_pattern_risk_mappings.ipynb  # Phase 3 review template
```

## Key Design Decisions

### License Compliance (Hard Constraint)
- **No prose storage**: Problem/solution/consequences text NOT stored
- **All fields <300 chars**: Guardrail prevents accidental prose capture
- **Metadata focus**: name, type, principles, stakeholders, lifecycle, URL only
- **Attribution**: Every pattern links to CSIRO source for full descriptions

### Relation Building (Phase 3 Deferred)
- **Curated-first approach**: Manual EU AI Act→Risk mappings in CSV, reviewed before merge
- **Confidence annotations**: Each mapping rated low/medium/high with rationale
- **Placeholder code**: Principle-based matching ready, waits for Atlas Nexus risk data
- **Human review**: Integration requires approval notebook, not auto-merged

### Query API Design
- **In-memory store**: Patterns loaded once on first query (lazy singleton)
- **Substring matching**: Queries like `get_patterns_for_principle('fairness')` match substring case-insensitively
- **Return raw dicts**: No custom objects; consumers iterate/filter as needed
- **Optional fields**: Patterns may lack lifecycle_phase, objective, etc.; queries handle gracefully

## Testing Strategy

### Ingestion Tests (test_ingest.py)
- Pattern count ≥50 ✅
- File sizes <2 KB (no prose) ✅
- Required fields present (id, name, type, sourceUrl) ✅
- License documented (CC BY-NC-ND 4.0) ✅
- No suspiciously long fields ✅

### API Tests (test_lib.py)
- get_all_patterns() returns list of dicts ✅
- get_pattern(id) retrieves by ID ✅
- Query methods filter correctly ✅
- Case-insensitive substring matching works ✅
- Catalogue info includes license ✅
- Consistency: repeated queries return same results ✅

## Next Steps: Phase 3b (If Pursuing Risk Mapping)

1. **Load core Atlas Nexus risks**: Implement principle_based_matching() to cross-risk/pattern principles
2. **Resolve related patterns**: Map pattern→pattern links (currently strings in CSV)
3. **Approve mappings**: Use review notebook to mark high-confidence edges
4. **Merge curated CSV**: Move approved mappings from CSV into pattern YAML files
5. **Implement get_patterns_for_risk()**: Query risks to find applicable patterns

## Known Limitations & Todos

- **Phase 3b deferred**: Pattern→risk mappings available in CSV; querying via risk_id awaits Phase 3 data loading
- **No lifecycle phase enum sync**: appliesToLifecyclePhase currently string; could align with AiLifecyclePhase enum in future
- **No validation against core schema**: Pattern instances validated against local common.yaml; full validation against imported core schema deferred
- **Metadata refresh**: Scraper could be re-run quarterly; currently one-time ingestion

## References

- **CSIRO Catalogue**: https://research.csiro.au/ss/science/projects/responsible-ai-pattern-catalogue/
- **CSIRO Papers**: Research outputs mapping patterns to EU AI Act, ISO/IEC 42001
- **AI Atlas Nexus**: https://github.com/IBM/ai-atlas-nexus
- **LinkML**: https://linkml.io/
- **CC BY-NC-ND 4.0**: https://creativecommons.org/licenses/by-nc-nd/4.0/

---

**Extension Status**: Phase 0-2 & 4-6 complete; Phase 3 (relation building) available for manual review via CSV + notebook.
