# 15. FILE AND FOLDER SPEC

This is the recommended working project structure.

```text
brain_consensus_project/
  README.md
  docs/
    MASTER_PLAN.md
    PROJECT_SCOPE.md
    PROJECT_LOG.md
    CLAIMS_AND_SOURCES.md
    KNOWN_ISSUES.md
    VALIDATION_GATES.md
    VALIDATION_RUNBOOK.md
    INTEGRATION_STATUS.md
    DECISION_LOG.md
    RISK_REGISTER.md
    DATASET_REGISTRY.csv
    VISUALIZATION_ROADMAP.md
    BOOTSTRAP_REPORT.md
    REPO_STRUCTURE.md
    INITIALIZATION_CHECKLIST.md
    VALIDATION_REPORTS/
    AGENT_SUMMARIES/
    templates/
  configs/
    datasets.yaml
    preprocessing.yaml
    connectivity.yaml
    consensus.yaml
    comparison.yaml
    models.yaml
    visualization.yaml
    validation_rules.yaml
  data_raw/
  data_bids/
  data_intermediate/
  data_processed/
  notebooks/
  src/
    acquisition/
    harmonization/
    preprocessing/
    connectivity/
    consensus/
    comparison/
    ml/
    visualization/
    utils/
  scripts/
    bootstrap_repo.py
    run_validation.py
    check_docs_structure.py
    check_claims_sources.py
    check_agent_handoff.py
    check_gate_compliance.py
  tests/
  outputs/
    tables/
    figures/
    frames/
    videos/
    reports/
```

## Folder purpose notes

### docs/
Control and memory layer for humans and agents.

### docs/VALIDATION_REPORTS/
Stores persistent validation outputs so the project state can be audited over time.

### docs/templates/
Optional place to hold stable handoff, log, issue, and reporting templates once the live repo has been bootstrapped.

### configs/
Versioned and frozen settings. These make reruns and comparisons trustworthy.

### data_raw/
Original downloads. Never silently overwrite.

### data_bids/
Standardized or BIDS-aligned data representations.

### data_intermediate/
Outputs between major steps, useful for debugging and visualization later.

### data_processed/
Stable processed data ready for comparison or modeling.

### src/
Code, separated by project stage.

### scripts/
Operational and validation helpers. These reduce manual burden and enforce consistency.

### tests/
Basic checks for schemas, shapes, config validity, and reproducibility expectations.

### outputs/frames/
Store frame-level assets for animation or video construction later.

### outputs/videos/
Final video exports and encoded visual comparisons.

## Naming rules

- include dates in logs and summaries
- include dataset identifiers in derived outputs
- include config version or hash when possible
- avoid vague names like `final.csv` or `new_results.ipynb`
- include agent identifiers in agent summaries and validator outputs
- make validation reports timestamped and immutable once written

## Minimum reproducibility expectation

Every major output should be traceable to:
- dataset source
- preprocessing config
- connectivity config
- run date
- code path or script
- current project phase or gate

## Validator expectation

Every meaningful work cycle should be checkable by:
- script-level validation under `scripts/`
- a written validation report
- Agent 09 review or controller acceptance
