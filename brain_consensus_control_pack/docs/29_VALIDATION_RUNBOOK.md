# 29. VALIDATION RUNBOOK

This document explains how validation should be run during the project.

## 1. Why validation is mandatory

This project is large, multi-agent, documentation-heavy, and scientifically ambitious. Without validation, it is too easy to accumulate:
- silent doc drift
- unsupported assumptions
- broken handoffs
- missing logs
- skipped gates
- irreproducible outputs

Validation therefore has two layers:
1. **automated external scripts**
2. **Agent 09 semantic review**

## 2. When to run validation

Run validation:
- after Agent 00 completes bootstrap
- after any meaningful update to docs, configs, or scripts
- before accepting a gate as passed
- before integrating a worker agent's output into canonical files
- before handing work to the next downstream technical agent
- before major reporting or visualization milestones

## 3. Validation sequence

### Step 1
Run the automated validator, for example:

```bash
python scripts/run_validation.py --project-root .
```

### Step 2
Inspect the generated validation report.

### Step 3
Pass the changed files, latest handoff, and validation report to Agent 09.

### Step 4
Have Agent 09 issue PASS / PASS WITH WARNINGS / FAIL.

### Step 5
Only then should the controller integrate or reject the work.

## 4. What the automated validator should check

- required docs exist
- required sections exist in handoffs
- claims tracker fields are populated
- gate status is not obviously violated
- validation reports directory exists
- file/folder hygiene is acceptable
- outputs referenced in summaries exist where feasible

## 5. What Agent 09 should check

- scope discipline
- hidden uncertainty
- premature progression beyond gate
- contradictions with master plan
- missing supporting updates to issues/logs/claims
- whether the work actually helps downstream agents

## 6. Severity levels

### PASS
No blocking issues found.

### PASS WITH WARNINGS
Work can be integrated, but non-blocking issues must be tracked.

### FAIL
Work must be revised before integration.

## 7. Minimum report retention

Keep:
- the latest validation report
- timestamped historical reports for major milestones

Do not overwrite milestone validation history without archiving.

## 8. Relationship to Agent 08

Agent 09 does not replace peer-reviewed evidence work. If a foundational claim appears without support, Agent 09 should:
- flag it
- require a claims-tracker entry
- recommend Agent 08 review

## 9. Recommended controller habit

The controller should treat validation as a gate, not a decoration. If validation is skipped repeatedly, the project will become fragile.
