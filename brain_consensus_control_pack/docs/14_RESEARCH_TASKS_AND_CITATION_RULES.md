# 14. RESEARCH TASKS AND CITATION RULES

## 1. Purpose

This document defines the evidence work required to support the project scientifically and methodologically.

## 2. Core rule

No major construction becomes "official" until it is logged as a claim and backed by peer-reviewed literature.

## 3. Evidence categories

### A. Graph modeling justification
Research question:
Why is graph-based modeling a principled fit for oscillatory brain interaction data?

Needed:
- network neuroscience framing
- synchronization and connectivity rationale
- why relational structure is not incidental

Output file:
- `background_graph_justification.md`

### B. Multi-band integration justification
Research question:
Why is single-band isolation too reductive?

Needed:
- concurrent oscillatory regime literature
- cross-band integration or coordination rationale
- arguments for treating the system jointly rather than as disconnected layers

Output file:
- `background_multiband_justification.md`

### C. Consensus/reference modeling justification
Research question:
Why use a consensus or normative reference rather than only clustering sparse cohort data directly?

Needed:
- normative modeling or reference-template logic
- stability benefits
- limitations and appropriate wording

Output file:
- `background_consensus_justification.md`

### D. Cohort heterogeneity justification
Research question:
Why might tinnitus or deafness cohorts contain multiple mechanistic patterns?

Needed:
- heterogeneity literature
- phenotype vs mechanism distinction
- why subgroup discovery is scientifically meaningful

Output file:
- `background_heterogeneity.md`

### E. Harmonization risk justification
Research question:
Why might multiple public datasets need to be combined, and what are the dangers?

Needed:
- site effects
- acquisition differences
- modality and protocol bias
- why source-dataset labels must be preserved

Output file:
- `background_harmonization_risks.md`

### F. Tooling justification
Research question:
Why use BIDS, MNE-BIDS, MNE, and connectivity tooling?

Needed:
- standards support
- coordinate preservation
- reproducibility and neuroimaging ecosystem compatibility

Output file:
- `background_tooling_justification.md`

### G. Visualization and dynamic representation justification
Research question:
Why does this project need more than static tables?

Needed:
- interpretability benefits of network visualization
- temporal visualization benefits
- possibly literature on dynamic connectivity visualization

Output file:
- `background_visualization_justification.md`

## 4. Claims tracker structure

Each claim entry should contain:
- claim ID
- claim statement
- category
- why it matters
- supporting source(s)
- peer-reviewed yes/no
- status:
  - unverified
  - provisional
  - accepted
  - challenged
- notes or caveats

## 5. Citation standards

### Mandatory standards
- prioritize peer-reviewed sources for foundational claims
- use primary sources when possible
- distinguish dataset-description sources from scientific-interpretation sources
- distinguish methods documentation from empirical validation papers

### Do not
- use blog posts or casual web pages as sole support for scientific claims
- treat documentation as proof that a method is scientifically appropriate
- cite one paper and act as if debate no longer exists

## 6. Interaction with build agents

If a build agent introduces a new assumption, the evidence agent should:
1. add it to the claims tracker
2. mark it provisional if currently unsupported
3. gather literature
4. notify the controller whether the assumption can safely be treated as accepted

## 7. Required cautionary language

The following terms require care:
- "ground truth"
- "proved"
- "biomarker"
- "causal"
- "diagnostic"
- "reconstruction"
- "abnormal"

If used, they should be justified or softened based on the evidence.

## 8. Minimum evidence review cadence

At the end of every major stage, review:
- new claims introduced
- claims resolved
- claims still unsupported
