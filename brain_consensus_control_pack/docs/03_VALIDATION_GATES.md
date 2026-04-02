# 03. VALIDATION GATES

This document defines the required gates that prevent premature progression.

## Gate 1. Dataset Gate

### Purpose
Confirm that candidate datasets are understood well enough to be safely included in planning.

### Must be true
- dataset name and access path recorded
- modality recorded
- cohort type recorded
- raw time-series availability recorded
- sensor coordinate availability recorded
- MRI availability recorded if relevant
- BIDS status recorded
- expected role assigned
- access or licensing constraints noted
- harmonization risks noted

### Evidence required
- dataset registry entry
- short written justification for role assignment

### Failure examples
- dataset listed without knowing whether it contains raw time series
- unknown whether source localization is possible
- disease relevance assumed rather than checked

---

## Gate 2. Harmonization Gate

### Purpose
Ensure datasets can be brought into a common operational schema without silent losses.

### Must be true
- metadata mapping documented
- subject identifier handling documented
- sensor or region mapping documented
- coordinate information preserved if available
- acquisition provenance preserved
- conversion assumptions recorded
- dataset-specific limitations logged

### Evidence required
- mapping rules document
- example harmonized metadata output
- integration status update

### Failure examples
- sensor positions dropped during conversion
- site differences ignored
- region labels assumed comparable without mapping

---

## Gate 3. Preprocessing Gate

### Purpose
Confirm raw data is processed in a stable and interpretable way.

### Must be true
- preprocessing config exists
- pipeline runs end to end on pilot data
- basic quality checks performed
- artifact handling documented
- output files reproducible from config
- preprocessing caveats written down

### Evidence required
- pilot run summary
- example output inventory
- updated project log

### Failure examples
- a script ran but no one checked the outputs
- bad channels or artifacts not documented
- multiple preprocessing variants mixed without provenance

---

## Gate 4. Connectivity and Graph Gate

### Purpose
Confirm connectivity outputs and graph constructions are coherent and reproducible.

### Must be true
- band definitions documented
- time-window definitions documented
- connectivity metric definitions documented
- output tensor or structure shape documented
- graph summaries generated
- provenance preserved

### Evidence required
- connectivity config
- sample tensor summary
- graph summary outputs
- decision log entry for any metric choice

### Failure examples
- unknown what connectivity measure was used
- inconsistent band definitions between datasets
- graph outputs generated without shape verification

---

## Gate 5. Consensus Reconstruction Gate

### Purpose
Ensure the reference model is built transparently and defensibly.

### Must be true
- reference datasets selected and justified
- aggregation method documented
- uncertainty or confidence estimates included if feasible
- mapping across subjects or regions explained
- limitations of the reference recorded
- terminology avoids unjustified absolute claims

### Evidence required
- consensus build summary
- consensus summary tables or plots
- claims tracker update

### Failure examples
- treating consensus output as unquestioned ground truth
- unclear aggregation logic
- mixing subjects from incompatible schemas without documentation

---

## Gate 6. Cohort Comparison Gate

### Purpose
Ensure deviations from the reference are measured cleanly.

### Must be true
- comparison metrics documented
- source-dataset labels preserved
- cohort labels verified
- directly comparable vs proxy-level features distinguished
- deviation outputs interpretable
- uncertainty recorded

### Evidence required
- subject deviation table
- short analysis summary
- issue log if comparability is partial

### Failure examples
- cohort scores produced without knowing whether the features were fully comparable
- source dataset confounds ignored
- deviations computed on mismatched spaces

---

## Gate 7. Modeling Gate

### Purpose
Ensure downstream models are built on stable representations.

### Must be true
- baseline features frozen
- train/test or validation logic documented
- model objective clear
- interpretation strategy documented
- failure cases reviewed
- source-dataset effects considered

### Evidence required
- modeling summary
- performance table
- feature or importance summary
- uncertainty notes

### Failure examples
- jumping to complex models before stable baseline features exist
- interpreting model output without checking confounds
- reporting performance without reproducible configs

---

## Gate 8. Visualization and Video Gate

### Purpose
Ensure visuals faithfully represent the data and are reusable.

### Must be true
- plotting inputs trace back to documented outputs
- frame generation logic documented if animation is used
- annotations and highlights are reproducible
- side-by-side cohort comparisons use consistent scales
- video export decisions logged

### Evidence required
- visualization roadmap update
- sample figures or frames
- output inventory

### Failure examples
- visuals created from ad hoc notebooks without reproducibility
- inconsistent color scales across cohort videos
- animations that cannot be regenerated

---

## Release rule

No major milestone is considered complete until all relevant gates are passed and logged in the integration status document.


## Validation enforcement

For meaningful milestones, gate checks should be supported by:
1. the automated external validator under `scripts/`
2. a review by Agent 09 or explicit controller acceptance

A gate is stronger when both layers agree.
