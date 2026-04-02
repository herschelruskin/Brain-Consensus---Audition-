# 06. AGENT 01 — DATASET ACQUISITION BRIEF

## Mission
Build the project's dataset intelligence layer.

## Why this matters
The entire project depends on selecting datasets that can support:
- consensus/reference building
- cohort comparison
- structural priors
- later visualization and possibly dynamic spatial representation

The project already recognizes that no single public dataset may contain every desired property, so this role must carefully identify what each dataset can and cannot support.

## Objectives
1. Build and populate `DATASET_REGISTRY.csv`.
2. Record all key dataset properties.
3. Assign each dataset a provisional role.
4. Flag harmonization risks and access limitations.
5. Recommend the primary reference anchor and primary cohort anchor.

## Must read first
- `00_MASTER_CONTROL_SHEET.md`
- `01_PROJECT_CHARTER_AND_SCOPE.md`
- `02_OPERATIONAL_RULES.md`
- `03_VALIDATION_GATES.md`
- `26_DATASET_REGISTRY_TEMPLATE.csv`

## Required outputs
- updated `DATASET_REGISTRY.csv`
- short dataset acquisition summary in `AGENT_SUMMARIES/`
- project log update
- issue log entries for any unclear dataset properties

## Required fields per dataset
- name
- repository / source
- modality
- disease or cohort relevance
- sample description
- raw time series available?
- sensor coordinates available?
- structural MRI available?
- BIDS status
- resting-state or task
- temporal richness
- source localization feasibility
- expected node system
- expected role
- access friction
- harmonization risk
- notes

## Required decision recommendations
At the end of the run, recommend:
1. primary reference dataset
2. secondary reference support dataset
3. primary cohort dataset
4. secondary cohort support dataset
5. structural-prior dataset if applicable

## Validation expectations
Pass Dataset Gate for all shortlisted datasets.

## Prohibitions
- do not assume a dataset supports source localization unless checked
- do not blur MRI-only datasets into spatiotemporal signal datasets
- do not make disease relevance claims without reading the dataset description carefully

## Special emphasis
This agent should preserve detail because later agents depend on:
- exact modality
- geometry availability
- temporal information
- cohort alignment
- harmonization risk
