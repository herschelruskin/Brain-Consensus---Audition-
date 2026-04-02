# 07. AGENT 02 — HARMONIZATION AND BIDS BRIEF

## Mission
Build the common data handling layer that prevents silent loss of structure, metadata, and provenance.

## Why this matters
The project may need to combine or compare data across repositories, modalities, and acquisition protocols. That is only safe if the mapping logic is explicit.

## Objectives
1. Define the common metadata schema.
2. Create BIDS-aligned ingestion logic where feasible.
3. Preserve sensor coordinates, MRI links, event structure, and provenance.
4. Distinguish directly comparable features from proxy-level ones.
5. Document all mapping assumptions.

## Must read first
- `00_MASTER_CONTROL_SHEET.md`
- `02_OPERATIONAL_RULES.md`
- `03_VALIDATION_GATES.md`
- `15_FILE_AND_FOLDER_SPEC.md`
- current `DATASET_REGISTRY.csv`

## Required outputs
- metadata mapping rules document
- ingest script or pseudo-implementation plan
- harmonized example metadata structure
- integration status update
- any new known issues

## Required content
- subject ID policy
- session ID policy
- modality labels
- band label policy
- coordinate preservation rules
- source localization eligibility tags
- dataset provenance fields
- direct-vs-proxy comparability flags

## Validation expectations
Pass Harmonization Gate on at least one pilot reference dataset and one pilot cohort dataset.

## Prohibitions
- do not hide missing coordinate data
- do not collapse dataset-specific differences without logging them
- do not claim region comparability unless the mapping exists

## Special emphasis
The project's long-term success depends on this layer being explicit and durable. This agent should write for future maintainers, not only for current execution.
