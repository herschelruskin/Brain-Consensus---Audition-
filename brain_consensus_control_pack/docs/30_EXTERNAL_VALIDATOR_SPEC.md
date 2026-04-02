# 30. EXTERNAL VALIDATOR SPEC

This document defines the intended behavior of the automated validator scripts.

## 1. Purpose

Reduce manual burden by checking the repo mechanically after each meaningful work cycle.

## 2. Validation domains

### A. Documentation integrity
- required docs exist
- core docs are non-empty
- validation reports directory exists
- agent summaries directory exists

### B. Agent handoff integrity
- latest handoff contains required sections
- status flag is present
- files touched are named
- plain-English summary exists

### C. Claims and sources hygiene
- required columns/headings exist
- each claim row or section has support status
- peer-reviewed status field exists
- unsupported claims are flaggable

### D. Gate compliance
- current phase/gate is stated
- downstream work is not obviously marked complete without prior gate support
- integration status exists

### E. File hygiene
- expected folders exist
- no key control files are missing
- validator config exists

### F. Reproducibility hints
- configs directory exists
- scripts directory exists
- tests directory exists

## 3. Output requirements

The validator should output:
- console summary
- machine-readable JSON summary
- human-readable markdown report

## 4. Decision model

The validator itself should classify findings as:
- INFO
- WARNING
- ERROR

The validator should not be the final judge of scientific adequacy. That is Agent 09's job.

## 5. Extensibility

The validator is intentionally modular. It should be easy to add:
- stronger regex/section checks
- schema checks
- JSON/YAML config validation
- output artifact presence checks
- notebook warnings
- file ownership rules
