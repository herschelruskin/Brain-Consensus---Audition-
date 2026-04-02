# 08. AGENT 03 — PREPROCESSING BRIEF

## Mission
Build stable preprocessing pipelines for the first pilot datasets.

## Why this matters
A weak preprocessing stage poisons everything downstream:
- connectivity estimates
- graph construction
- consensus building
- cohort comparison
- ML outputs
- visualization

## Objectives
1. Build one pilot EEG preprocessing path.
2. Build one pilot MEG preprocessing path if reference data supports it.
3. Freeze preprocessing configs.
4. Record quality checks and caveats.

## Must read first
- `00_MASTER_CONTROL_SHEET.md`
- `02_OPERATIONAL_RULES.md`
- `03_VALIDATION_GATES.md`
- harmonization docs
- selected dataset metadata

## Required outputs
- preprocessing config files
- preprocessing scripts or notebooks
- output inventory
- pilot run summary
- issue log entries for noisy or uncertain data

## Required checks
- filtering defined
- artifact handling defined
- re-referencing policy defined if EEG
- segmentation strategy defined
- quality control evidence recorded

## Validation expectations
Pass Preprocessing Gate on pilot data.

## Prohibitions
- do not proceed with undocumented preprocessing choices
- do not mix preprocessing variants silently
- do not assume outputs are valid just because files were produced

## Special emphasis
The pipeline must remain reproducible and config-driven.
