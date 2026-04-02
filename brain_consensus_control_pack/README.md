# Brain Consensus Project Control Pack

This package is a control-document system for a large multi-agent research and build effort focused on:
- constructing a consensus spatiotemporal brain-network reference model from public neuroimaging data
- comparing tinnitus, deafness, and control cohorts against that reference
- preserving master-plan integrity across many agents or chat windows
- validating major scientific and methodological choices with peer-reviewed evidence
- keeping the pipeline modular enough for later feature expansion, multiple models, and strong visual/video outputs
- maintaining a validator layer so the project does not drift structurally or scientifically

## What this pack contains

### Core control docs
- `docs/00_MASTER_CONTROL_SHEET.md`
- `docs/01_PROJECT_CHARTER_AND_SCOPE.md`
- `docs/02_OPERATIONAL_RULES.md`
- `docs/03_VALIDATION_GATES.md`
- `docs/04_AGENT_HANDOFF_TEMPLATE.md`
- `docs/05_AGENT_BRIEFS_MASTER_INDEX.md`

### Agent briefs
- `docs/06_AGENT_01_DATASET_ACQUISITION_BRIEF.md`
- `docs/07_AGENT_02_HARMONIZATION_BIDS_BRIEF.md`
- `docs/08_AGENT_03_PREPROCESSING_BRIEF.md`
- `docs/09_AGENT_04_CONNECTIVITY_GRAPH_CONSTRUCTION_BRIEF.md`
- `docs/10_AGENT_05_CONSENSUS_RECONSTRUCTION_BRIEF.md`
- `docs/11_AGENT_06_COHORT_COMPARISON_BRIEF.md`
- `docs/12_AGENT_07_SUBGROUP_DISCOVERY_AND_ML_BRIEF.md`
- `docs/13_AGENT_08_WRITING_JUSTIFICATION_AND_EVIDENCE_BRIEF.md`
- `docs/27_AGENT_00_REPO_BOOTSTRAP_BRIEF.md`
- `docs/28_AGENT_09_VALIDATION_AND_QA_BRIEF.md`

### Research and support docs
- `docs/14_RESEARCH_TASKS_AND_CITATION_RULES.md`
- `docs/15_FILE_AND_FOLDER_SPEC.md`
- `docs/16_STATUS_TRACKING_TEMPLATE.md`
- `docs/17_VISUALIZATION_AND_VIDEO_ROADMAP.md`
- `docs/18_RISK_REGISTER_TEMPLATE.md`
- `docs/19_DECISION_LOG_TEMPLATE.md`
- `docs/29_VALIDATION_RUNBOOK.md`
- `docs/30_EXTERNAL_VALIDATOR_SPEC.md`
- `docs/31_AGENT_00_BOOTSTRAP_CHECKLIST.md`
- `docs/32_VALIDATION_REPORT_TEMPLATE.md`

### Templates for live project use
- `docs/20_MASTER_PLAN_TEMPLATE.md`
- `docs/21_PROJECT_LOG_TEMPLATE.md`
- `docs/22_CLAIMS_AND_SOURCES_TEMPLATE.md`
- `docs/23_KNOWN_ISSUES_TEMPLATE.md`
- `docs/24_INTEGRATION_STATUS_TEMPLATE.md`
- `docs/25_AGENT_SUMMARY_TEMPLATE.md`
- `docs/26_DATASET_REGISTRY_TEMPLATE.csv`

### Ready-to-paste prompts
- `prompts/agent_00_repo_bootstrap_prompt.md`
- `prompts/agent_01_dataset_acquisition_prompt.md`
- `prompts/agent_02_harmonization_bids_prompt.md`
- `prompts/agent_03_preprocessing_prompt.md`
- `prompts/agent_04_connectivity_graph_prompt.md`
- `prompts/agent_05_consensus_reconstruction_prompt.md`
- `prompts/agent_06_cohort_comparison_prompt.md`
- `prompts/agent_07_subgroup_ml_prompt.md`
- `prompts/agent_08_writing_evidence_prompt.md`
- `prompts/agent_09_validation_qa_prompt.md`

### Scripts and validator config
- `scripts/bootstrap_repo.py`
- `scripts/run_validation.py`
- `scripts/check_docs_structure.py`
- `scripts/check_claims_sources.py`
- `scripts/check_agent_handoff.py`
- `scripts/check_gate_compliance.py`
- `configs/validation_rules.yaml`

## How to use this pack

1. Read `docs/00_MASTER_CONTROL_SHEET.md` first.
2. Run **Agent 00** or manually use `scripts/bootstrap_repo.py` to create the live project structure from this control pack.
3. Instantiate the live project files from the templates in `docs/20` through `docs/26`.
4. Start with a small number of agents only.
5. Require every agent to update the control documents and return a structured handoff.
6. Run the external validator and use Agent 09 before accepting major work.
7. Do not allow any major pipeline step to advance unless the relevant validation gate is passed.
8. Keep all foundational scientific claims tied to peer-reviewed sources in the claims tracker.
9. Preserve room for future expansion: more features, more models, stronger visualization, and video export.

## Design principles

- No silent context loss
- No code without English summaries
- No major scientific assumption without literature support
- No uncontrolled branching of agent work
- No shaky pipeline progression without gate checks
- No premature lock-in to a single feature set, connectivity metric, or model family
- No acceptance without validation
