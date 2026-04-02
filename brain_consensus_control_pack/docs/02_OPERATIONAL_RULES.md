# 02. OPERATIONAL RULES

## 1. Communication rules

### 1.1 Every agent must write in plain English
Even when doing technical work, each agent must explain:
- what it did
- why it did it
- what assumptions it made
- what remains uncertain

### 1.2 Frequent summary requirement
Agents must summarize progress frequently enough that work can be resumed in another context window without reconstructing hidden reasoning from code or logs.

### 1.3 Summary docs are mandatory
Every agent must update or create:
- `AGENT_SUMMARIES/<agent_name>_latest.md`
- relevant entries in `PROJECT_LOG.md`
- any affected issue, decision, or evidence trackers

## 2. Documentation rules

### 2.1 Code and config must not be the only memory
If a design choice exists only in code, it does not officially exist.

### 2.2 Project control documents outrank chat memory
The latest state of the project is whatever is recorded in the control documents, not what someone vaguely remembers from a chat.

### 2.3 Any schema change must be recorded
Any change to:
- metadata mapping
- tensor shape
- feature definition
- band definitions
- connectivity metric set
- model input schema
must be logged in the decision log and integration status docs.

## 3. Validation rules

### 3.1 No stage is done because it ran once
A stage is complete only if:
- outputs are interpretable
- validation checks passed
- uncertainties are documented
- the relevant gate is cleared

### 3.2 Peer-reviewed support rule
Any major scientific statement or methodological justification must be supported by peer-reviewed sources before it becomes part of the accepted plan.

### 3.3 Provenance rule
Any derived output must preserve:
- source dataset
- modality
- preprocessing version
- config version
- run date
- major caveats

## 4. Agent management rules

### 4.1 Use bounded scopes
Every agent assignment must be small enough to complete cleanly and summarize cleanly.

### 4.2 Avoid broad speculative branching
Agents should not invent large new directions without controller approval.

### 4.3 Keep active build agents limited
The project should not have more active technical branches than the controller can realistically integrate.

## 5. Pipeline rules

### 5.1 Always start with pilot data
New pipelines should first be tested on a small subset or one representative dataset.

### 5.2 Freeze configs before comparison
Before comparing outputs across datasets or methods, freeze the relevant config versions.

### 5.3 Preserve expandable design
Leave room for:
- multiple connectivity metrics
- multiple feature sets
- multiple models
- source-space upgrades
- video-ready outputs later

## 6. Visualization rules

### 6.1 Save intermediate structures for later animation
Do not only save final summary tables.

### 6.2 Visualization must support scientific interpretation
Plots and videos are not decorative. They should help identify:
- network structure
- deviations
- cohort differences
- temporal evolution
- regional importance

## 7. Failure visibility rule

If something is broken, uncertain, partially valid, or methodologically weak, it must be written down in:
- `KNOWN_ISSUES.md`
- `PROJECT_LOG.md`
- relevant agent summary

Silence is not allowed.
