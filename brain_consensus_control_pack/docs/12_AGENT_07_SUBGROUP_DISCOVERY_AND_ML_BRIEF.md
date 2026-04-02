# 12. AGENT 07 — SUBGROUP DISCOVERY AND ML BRIEF

## Mission
Analyze between-group and within-group structure using stable comparison features, then test baseline models before any heavier architecture.

## Why this matters
The project explicitly allows for the possibility that deafness or tinnitus are not single-pathology groups. This agent explores whether deviation features reveal substructure as well as group-level separation.

## Objectives
1. Run within-group clustering on deviation features.
2. Run between-group baseline classification or discrimination.
3. Identify salient nodes, bands, or time windows where feasible.
4. Document confounds and avoid premature complexity.

## Must read first
- `00_MASTER_CONTROL_SHEET.md`
- `03_VALIDATION_GATES.md`
- cohort comparison outputs
- claims tracker for interpretation support
- known issues

## Required outputs
- group comparison summary
- subgroup discovery summary
- model performance tables
- feature-importance or salience outputs
- recommendations for future expanded models

## Modeling order
1. simple interpretable baselines
2. richer classical models
3. only then graph-oriented or temporal deep models if warranted

## Validation expectations
Pass Modeling Gate.

## Prohibitions
- do not jump directly to complex GNNs or spatiotemporal deep models before the baseline representation is stable
- do not interpret subgroup structure as real without checking whether it may reflect source-dataset differences
- do not present performance without reproducible config references

## Special emphasis
This agent should identify what distinctions appear between and within groups, while staying appropriately skeptical.
