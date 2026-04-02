# 11. AGENT 06 — COHORT COMPARISON BRIEF

## Mission
Compare tinnitus, deafness, and control cohorts against the consensus/reference model.

## Why this matters
The project's actual scientific interest lies in whether cohorts differ from the reference and from each other, and whether any cohort contains multiple structural-dynamic patterns.

## Objectives
1. Build subject-level deviation metrics.
2. Summarize deviation patterns by cohort.
3. Distinguish direct comparability from proxy-level comparability.
4. Preserve source-dataset labels for confound checks.

## Must read first
- `00_MASTER_CONTROL_SHEET.md`
- `03_VALIDATION_GATES.md`
- consensus documentation
- harmonization documentation
- graph output schemas

## Required outputs
- subject deviation table
- cohort summary table
- deviation plots
- issue log entries for partial comparability
- recommendations for subgroup analysis

## Comparison families to consider
- distance-based
- topological
- regional
- temporal-pattern based

## Validation expectations
Pass Cohort Comparison Gate.

## Prohibitions
- do not hide comparability caveats
- do not report cohort differences without preserving source-dataset provenance
- do not overinterpret deviations if the reference match is partial

## Special emphasis
This agent should be careful with language. Strong claims require both methodological clarity and literature support.
