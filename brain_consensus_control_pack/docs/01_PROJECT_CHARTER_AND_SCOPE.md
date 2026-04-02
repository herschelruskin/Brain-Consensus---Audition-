# 01. PROJECT CHARTER AND SCOPE

## 1. Problem statement

The original brain-network project used multilayer adjacency matrices across oscillatory bands and compared clustering methods. That was useful as a starting point, but it did not fully address the richer scientific problem. The current project widens the scope from "which clustering method works best on a limited graph dataset?" to:

- how can a consensus spatiotemporal brain-network reference be built from richer public data?
- how can limited cohort datasets be compared against that reference without overclaiming?
- how can graph-based features help identify both between-group differences and within-group heterogeneity?
- how can the final product support strong graphical and dynamic visual representation?

## 2. In-scope goals

### 2.1 Scientific goals
- justify graph modeling for oscillatory brain connectivity
- justify multi-band integration over isolated single-band treatment
- justify cautious use of consensus/reference modeling
- justify cohort heterogeneity analysis
- compare tinnitus, deafness, and control subjects or cohorts against a consensus/reference model

### 2.2 Data goals
- discover suitable public datasets
- classify datasets by role and quality
- preserve acquisition and provenance detail
- harmonize modalities carefully
- keep room for later dataset expansion

### 2.3 Technical goals
- use explicit configs
- support modular data ingestion
- support EEG and MEG where feasible
- compute band/time-windowed connectivity
- produce graph summaries and deviation scores
- support multiple downstream models later

### 2.4 Output goals
- clear control documents
- tables and figures
- visual maps and later video outputs
- reproducible pipeline descriptions
- explicit risk and limitations records

## 3. Out-of-scope for the first implementation wave

These can be future expansions but should not derail the early build:

- final clinical claims about diagnosis or treatment
- claiming the consensus model is true ground truth
- fully solved spatial source reconstruction for all datasets
- complex spatiotemporal GNNs before baseline features are stable
- merging all datasets at subject level without harmonization controls
- fully polished production video tools before the data representation is stable

## 4. Core assumptions to test, not merely assume

- graph structure is the right primary representation for this problem
- integrating multiple oscillatory bands is more meaningful than treating each alone
- consensus/reference modeling is safer than forcing sparse cohort datasets to stand alone
- cohort labels may hide multiple mechanisms
- dynamic and spatial features may reveal information that static single-layer graphs obscure

These assumptions must appear in the claims tracker and be backed by literature.

## 5. Architecture principle

This project should be able to survive:
- more data
- more features
- more models
- richer visualization
- revision of any one module without collapsing the rest

## 6. Project success metrics

### Scientific
- claims are evidence-supported
- limitations are explicit
- heterogeneity is not ignored

### Engineering
- pipeline stages are reproducible
- handoffs are clean
- validation gates are real

### Communication
- every stage can be summarized in plain English
- visuals are informative
- final outputs can be used in a report or presentation
