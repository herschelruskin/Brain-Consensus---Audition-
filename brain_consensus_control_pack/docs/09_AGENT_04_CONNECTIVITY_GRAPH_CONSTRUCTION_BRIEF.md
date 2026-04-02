# 09. AGENT 04 — CONNECTIVITY AND GRAPH CONSTRUCTION BRIEF

## Mission
Convert preprocessed signals into comparable band/time-windowed connectivity structures and graph summaries.

## Why this matters
This stage operationalizes the project's core scientific idea: oscillatory dynamics represented as structured relational data.

## Objectives
1. Define connectivity metrics for the pilot phase.
2. Define band and time-window policies.
3. Produce canonical connectivity outputs.
4. Export graph summaries for later deviation and ML analysis.
5. Preserve provenance and comparability flags.

## Must read first
- `00_MASTER_CONTROL_SHEET.md`
- `03_VALIDATION_GATES.md`
- preprocessing docs
- claims tracker for any metric justification needs

## Required outputs
- connectivity config
- connectivity output schema
- graph summary tables
- sample tensor summaries
- decision log entries for any metric choices

## Minimum graph summaries
- density
- degree-related summaries
- clustering coefficient
- centrality summaries
- modularity or community-relevant summaries where feasible
- spectral summaries where feasible

## Validation expectations
Pass Connectivity and Graph Gate.

## Prohibitions
- do not change band definitions ad hoc across datasets
- do not compute graph metrics without preserving what connectivity metric created the graph
- do not flatten outputs so aggressively that later video or regional mapping becomes impossible

## Special emphasis
Save outputs in a form that can later support:
- consensus reconstruction
- deviation scoring
- static plotting
- animation frame generation
