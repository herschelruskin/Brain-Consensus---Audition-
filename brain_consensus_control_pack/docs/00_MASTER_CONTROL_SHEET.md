# 00. MASTER CONTROL SHEET

## 0. Purpose of this document

This is the single most important control document for the project. It exists to prevent failure through:
- context fragmentation
- undocumented assumptions
- weak handoffs
- premature parallelization
- insufficient validation
- literature-free design choices
- shaky pipelines that drift from the original aim
- uncontrolled file sprawl
- silent divergence between agent chats
- broken reproducibility and weak audit trails

This document should be treated as the project's operational constitution.

---

## 1. Project identity

### Working project name
**Consensus Spatiotemporal Brain-Network Reconstruction and Cohort Deviation Analysis**

### Core objective
Construct a **consensus spatiotemporal brain-network reference model** from richer public neuroimaging data, then compare tinnitus, deafness, and control cohorts against that reference using graph-based connectivity features and machine learning in order to identify:

1. **between-group differences**
2. **within-group heterogeneity**
3. **candidate regions, subnetworks, bands, or temporal motifs worth deeper study**
4. **rich visual and eventual video representations of network structure and deviation**

### Why this project exists
The initial multilayer brain-network clustering project established that:
- single-layer analysis is conceptually limited
- oscillatory brain activity should not be treated as if one band alone captures the system
- graph structure is a natural fit because the phenomenon is inherently relational
- the meaningful question is not only "which clustering method performs best?" but also "how do cohorts differ, and are cohorts internally heterogeneous?"
- the current dataset is limited for true spatiotemporal reconstruction, so a broader data acquisition strategy is needed
- a carefully documented, multi-agent workflow is necessary because the project scope is too large to manage safely in one volatile context window

---

## 2. Hard project rules

These are non-negotiable.

### Rule 1: No master-plan loss
The overall project plan must always remain recoverable by reading:
- `MASTER_PLAN.md`
- `PROJECT_LOG.md`
- `INTEGRATION_STATUS.md`
- `KNOWN_ISSUES.md`
- `CLAIMS_AND_SOURCES.md`
- the latest agent summaries
- the latest validation report

No agent is allowed to work in a way that makes the current state irrecoverable.

### Rule 2: No code-only progress
Every material change must be accompanied by plain-English explanation covering:
1. what was attempted
2. what changed
3. what worked
4. what failed
5. what remains uncertain

### Rule 3: No unsupported foundational claims
Any major methodological or scientific claim must be tracked in `CLAIMS_AND_SOURCES.md` and supported by peer-reviewed literature before it becomes an accepted assumption in the pipeline.

### Rule 4: No uncontrolled agent explosion
The project is large enough that too many simultaneous agents will increase noise and inconsistency. Only a manageable number of active build agents may run at once. Early phases should favor a small number of tightly-scoped agents.

### Rule 5: No progression without gates
No stage may be treated as complete until the relevant validation gate is passed.

### Rule 6: No irreversible architectural lock-in
The project must remain modular enough to support:
- new datasets
- expanded features
- alternate graph metrics
- multiple model families
- stronger visualization and video outputs later

### Rule 7: No untracked data harmonization assumptions
Any cross-dataset mapping, interpolation, sensor alignment, region mapping, source localization assumption, or pooled comparison rule must be logged.

### Rule 8: No visualization as an afterthought
Static and dynamic visualization must be planned from the start because the final scientific product should support:
- high-quality graphical representations
- temporal animations
- potentially cohort-difference videos with highlighted structures

### Rule 9: No silent file drift
The canonical repo structure and control docs must remain stable. If a path, filename, or folder rule changes, the change must be logged in the project log, decision log, and integration status.

### Rule 10: No acceptance without validation
No agent output becomes canonical until:
- the automated external validator has been run when applicable
- Agent 09 has reviewed the work or the controller has explicitly accepted a narrow exception
- any warnings or failures are logged

---

## 3. High-level scientific logic

The project is built on this logic chain:

1. **Oscillatory brain dynamics are concurrent**, not properly represented by isolated single-band snapshots alone.
2. **Brain connectivity is inherently relational**, so graph-based analysis is a principled modeling choice.
3. **Cohort comparison is central** because the real question is not only within-graph clustering but how tinnitus, deafness, and control groups differ.
4. **Cohorts may be internally heterogeneous**, meaning one diagnosis label may conceal multiple network-level mechanisms.
5. **The available datasets are complementary rather than perfect**, so consensus/reference modeling plus careful harmonization is more realistic than expecting one ideal source.
6. **A consensus reference model** can provide a stable frame against which limited cohort datasets may be compared.
7. **Graphical machine learning** may then identify between-group differences, within-group substructure, and candidate nodes/bands/time windows of interest.
8. **Strong visualization and video representation** are part of the scientific output, not post-hoc decoration.

---

## 4. Master build architecture

### Stage A. Acquisition and audit
Goal:
- identify candidate datasets
- document suitability, modality, cohort relevance, metadata richness, geometry, and harmonization risk
- assign each dataset a role

Dataset roles:
- reference-building
- cohort-comparison
- structural-prior support
- exploratory or fallback

### Stage B. Harmonization
Goal:
- bring datasets into a common operational schema
- use BIDS when possible
- preserve sensor coordinates, MRI linkage, temporal metadata, and acquisition provenance

### Stage C. Preprocessing
Goal:
- create stable EEG and MEG preprocessing pipelines
- generate clean, quality-controlled data ready for connectivity extraction

### Stage D. Connectivity and graph construction
Goal:
- produce time-windowed, band-specific connectivity structures
- store them in a canonical tensor-like representation
- export graph summaries

### Stage E. Consensus reconstruction
Goal:
- aggregate geometry-rich reference datasets into a consensus spatiotemporal model
- document aggregation logic and uncertainty

### Stage F. Cohort feature extraction
Goal:
- transform tinnitus, deafness, and control datasets into the same comparison space as far as the data permits

### Stage G. Cohort-vs-consensus comparison
Goal:
- compare every subject or cohort profile against the reference
- compute deviation metrics

### Stage H. Between-group and within-group analysis
Goal:
- identify systematic differences across cohorts
- identify subgroups within cohorts

### Stage I. Modeling
Goal:
- begin with interpretable baseline models
- later support graph-oriented and spatiotemporal models

### Stage J. Visualization and video
Goal:
- produce meaningful static graphics first
- later support animated reconstructions and side-by-side cohort difference videos

---

## 5. Canonical representation target

The shared target output should be documented as:

**node × node × band × time-window × subject**

Optional extensions:
- cohort dimension
- session dimension
- source-space location metadata
- uncertainty/confidence metadata
- dataset provenance metadata

This representation is conceptual. If some datasets cannot fully support it, the shortfall must be documented and comparison features must reflect that limitation rather than hide it.

---

## 6. Required live control files

The project must maintain these live documents:

- `docs/MASTER_PLAN.md`
- `docs/PROJECT_SCOPE.md`
- `docs/PROJECT_LOG.md`
- `docs/CLAIMS_AND_SOURCES.md`
- `docs/KNOWN_ISSUES.md`
- `docs/VALIDATION_GATES.md`
- `docs/INTEGRATION_STATUS.md`
- `docs/DATASET_REGISTRY.csv`
- `docs/RISK_REGISTER.md`
- `docs/DECISION_LOG.md`
- `docs/VISUALIZATION_ROADMAP.md`
- `docs/VALIDATION_RUNBOOK.md`
- `docs/VALIDATION_REPORTS/`
- `docs/BOOTSTRAP_REPORT.md`
- `docs/REPO_STRUCTURE.md`
- `docs/INITIALIZATION_CHECKLIST.md`
- `docs/AGENT_SUMMARIES/`

These are the memory spine of the project.

---

## 7. Agent roles

### Agent 00 — Repository and Documentation Bootstrap
Short-lived setup agent. Creates the live repo structure, localizes the control pack into working docs, initializes templates, and creates validator/helper scaffolding. Normally run once at the beginning, then only reused for major infrastructure migrations.

### Master Controller
Owns sequencing, approvals, integration, acceptance decisions, and the live master plan. The controller decides what may proceed and what must be returned for revision.

### Agent 01 — Dataset Acquisition
Builds the dataset registry, role assignment, access notes, and acquisition risk picture.

### Agent 02 — Harmonization and BIDS
Owns mapping rules, schema alignment, coordinate preservation, and BIDS-oriented operational structure.

### Agent 03 — Preprocessing
Builds EEG and MEG preprocessing pipelines and their reproducibility layer.

### Agent 04 — Connectivity and Graph Construction
Computes band/time connectivity outputs, graph summaries, and canonical representations.

### Agent 05 — Consensus Reconstruction
Builds the consensus/reference model and documents aggregation logic and uncertainty.

### Agent 06 — Cohort Comparison
Scores cohorts against the reference and creates deviation-feature outputs.

### Agent 07 — Subgroup Discovery and Machine Learning
Runs within-group clustering, between-group analysis, baseline models, and later graph-oriented models.

### Agent 08 — Writing, Justification, and Evidence
Maintains the evidence spine, peer-reviewed support, claims tracker, and science-facing narrative support.

### Agent 09 — Validation and QA Gatekeeper
Recurring validator agent. Reviews changed artifacts, checks compliance with gates and operating rules, reads automated validator reports, and issues PASS / PASS WITH WARNINGS / FAIL decisions.

---

## 8. Required agent output format

Every agent must return exactly this structure in its end-of-run summary:

1. Objective
2. Scope boundaries
3. Files read
4. Files created or updated
5. Methods used
6. Results
7. Validation performed
8. Problems or uncertainty
9. Required literature support
10. Recommended next action
11. Required controller decisions
12. Plain-English summary for context transfer
13. Status flag

No exceptions.

---

## 9. Validation doctrine

This project requires **two validation layers**:

### Layer 1: automated external validation
Mechanical checks over the repo, docs, handoffs, required sections, claims tracker fields, gate compliance, and file hygiene. This is implemented through scripts in `scripts/` and rules in `configs/validation_rules.yaml`.

### Layer 2: Agent 09 semantic validation
Human-like QA over scope discipline, unsupported interpretations, gate alignment, documentation completeness, and integration readiness.

No important change should skip both layers.

---

## 10. Early activation order

Preferred order of early activation:

0. Agent 00 — Repository and Documentation Bootstrap
1. Agent 01 — Dataset Acquisition
2. Agent 08 — Writing, Justification, and Evidence
3. Agent 02 — Harmonization and BIDS
4. Agent 09 — Validation and QA Gatekeeper
5. Agent 03 — Preprocessing
6. Agent 04 — Connectivity and Graph Construction
7. Agent 05 — Consensus Reconstruction
8. Agent 06 — Cohort Comparison
9. Agent 07 — Subgroup Discovery and Machine Learning

Do not launch all build agents at once.

---

## 11. Core handoff principle

Every working chat or agent run must leave behind:
- updated files or proposed patches
- a full handoff summary
- project-log updates
- issue tracking updates if uncertainty remains
- claims tracker updates if scientific assumptions were invoked
- enough plain English that another chat can continue without re-reading the whole history

If this is not true, the work is incomplete.

---

## 12. Final controller standard

The controller should only accept work that is:
- documented
- reproducible enough for its phase
- scientifically honest about uncertainty
- aligned with the master plan
- validated against the current gates
- easy for another agent to inherit safely
