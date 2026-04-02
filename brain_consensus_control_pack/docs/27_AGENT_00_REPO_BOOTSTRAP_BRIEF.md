# 27. AGENT 00 — REPOSITORY AND DOCUMENTATION BOOTSTRAP BRIEF

## Mission

Agent 00 is the repo and documentation infrastructure builder. This is a mostly one-time bootstrap role whose job is to turn the control pack into a live, navigable, documented project repo that downstream agents can safely use.

Agent 00 creates the working environment. It does not perform neuroscience analysis.

## Core responsibilities

1. create the project folder skeleton
2. localize the control-pack contents into a live repo structure
3. initialize canonical live docs from templates
4. create logging, issue-tracking, and handoff scaffolding
5. create or install validator/helper scripts
6. document naming/path conventions
7. generate a bootstrap report proving the repo is ready
8. avoid scientific overreach; this is infrastructure work

## What Agent 00 should create or initialize

### Canonical live docs
- `docs/MASTER_PLAN.md`
- `docs/PROJECT_SCOPE.md`
- `docs/PROJECT_LOG.md`
- `docs/CLAIMS_AND_SOURCES.md`
- `docs/KNOWN_ISSUES.md`
- `docs/VALIDATION_GATES.md`
- `docs/VALIDATION_RUNBOOK.md`
- `docs/INTEGRATION_STATUS.md`
- `docs/DECISION_LOG.md`
- `docs/RISK_REGISTER.md`
- `docs/DATASET_REGISTRY.csv`
- `docs/VISUALIZATION_ROADMAP.md`

### Bootstrap and structure docs
- `docs/BOOTSTRAP_REPORT.md`
- `docs/REPO_STRUCTURE.md`
- `docs/INITIALIZATION_CHECKLIST.md`

### Working directories
- all directories defined in `docs/15_FILE_AND_FOLDER_SPEC.md`

### Scripts and config
- validator/helper scripts under `scripts/`
- validator rules under `configs/validation_rules.yaml`

## Explicit non-goals

Agent 00 must not:
- choose datasets
- write biological interpretations
- invent unsupported scientific claims
- move the project beyond bootstrap readiness
- silently change the intended project architecture

## Required reads

- `docs/00_MASTER_CONTROL_SHEET.md`
- `docs/04_AGENT_HANDOFF_TEMPLATE.md`
- `docs/15_FILE_AND_FOLDER_SPEC.md`
- `docs/20_MASTER_PLAN_TEMPLATE.md`
- `docs/21_PROJECT_LOG_TEMPLATE.md`
- `docs/22_CLAIMS_AND_SOURCES_TEMPLATE.md`
- `docs/23_KNOWN_ISSUES_TEMPLATE.md`
- `docs/24_INTEGRATION_STATUS_TEMPLATE.md`
- `docs/25_AGENT_SUMMARY_TEMPLATE.md`
- `docs/26_DATASET_REGISTRY_TEMPLATE.csv`
- `docs/29_VALIDATION_RUNBOOK.md`
- `docs/31_AGENT_00_BOOTSTRAP_CHECKLIST.md`

## Required outputs

1. initialized live project tree
2. copied or localized control docs
3. bootstrap report
4. repo structure description
5. initialization checklist with pass/fail state
6. agent summary in the standard handoff format

## Validation expectations

Agent 00 should run:
- folder existence checks
- required-doc existence checks
- template instantiation checks
- script syntax checks where possible
- initial validator dry run if possible

## Success criteria

Agent 00 is complete when:
- the repo exists
- the live docs are initialized
- the directory structure matches the spec
- the validator scripts exist
- the bootstrap checklist is passed or clearly notes remaining issues
- the project is ready for Agent 01, Agent 08, and Agent 02

## Status expectation

Normally this agent should be run once. After bootstrap, it goes dormant unless the controller requests a structural migration or infrastructure upgrade.
