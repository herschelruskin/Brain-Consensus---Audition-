# 05. AGENT BRIEFS MASTER INDEX

This file lists the planned workstreams and how they fit together.

## Controller guidance

Do not launch every agent at once.

### Preferred early activation order
1. Agent 00 — Repository and Documentation Bootstrap
2. Agent 01 — Dataset Acquisition
3. Agent 08 — Writing, Justification, and Evidence
4. Agent 02 — Harmonization and BIDS
5. Agent 09 — Validation and QA Gatekeeper
6. Agent 03 — Preprocessing
7. Agent 04 — Connectivity and Graph Construction
8. Agent 05 — Consensus Reconstruction
9. Agent 06 — Cohort Comparison
10. Agent 07 — Subgroup Discovery and Machine Learning

### Practical guidance
- Agent 00 is normally run once to bootstrap the repo and documentation system.
- Agent 09 is recurring and should review every meaningful milestone.
- Agent 08 should often run in parallel with early technical work so the project never drifts too far beyond literature support.
- The Master Controller is not a worker agent. It owns sequencing, acceptance, integration, and escalation.

## Agent summary

### Agent 00
Bootstraps the live repo, localizes the control-pack contents, initializes canonical docs, sets up templates, helper scripts, and validation infrastructure.

### Agent 01
Builds the dataset registry and role assignment system.

### Agent 02
Designs and implements harmonization rules and BIDS-compatible handling.

### Agent 03
Builds pilot preprocessing pipelines.

### Agent 04
Computes connectivity outputs and graph structures.

### Agent 05
Constructs the consensus/reference model.

### Agent 06
Compares cohorts against the reference.

### Agent 07
Performs between-group, within-group, and model-based analysis.

### Agent 08
Maintains the evidence spine: peer-reviewed support, claims tracking, and writing justification.

### Agent 09
Runs validation and QA checks against documents, handoffs, gate status, file hygiene, and integration readiness.

## Mandatory shared files all agents must know about

- `MASTER_PLAN.md`
- `PROJECT_LOG.md`
- `CLAIMS_AND_SOURCES.md`
- `KNOWN_ISSUES.md`
- `VALIDATION_GATES.md`
- `INTEGRATION_STATUS.md`
- `DATASET_REGISTRY.csv`
- `DECISION_LOG.md`
- latest `AGENT_SUMMARIES/`
- latest validation report if one exists

## Coordination rule

Each agent must consult:
- the master control sheet
- its own brief
- the handoff template

before working.

## Acceptance rule

No worker output is considered canonical until:
1. the appropriate automated validation checks have been run when applicable,
2. Agent 09 or the controller has reviewed the result,
3. any warnings or failures have been logged.
