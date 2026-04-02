# 04. AGENT HANDOFF TEMPLATE

Use this exact structure for every agent run.

## 1. Objective
State the precise task you were assigned.

## 2. Scope boundaries
State what you were allowed to touch and what you explicitly did not touch.

## 3. Files read
List all control docs, code files, configs, notebooks, or data descriptions you used.

## 4. Files created or updated
List exact file names.

## 5. Methods used
Describe the procedure in plain English first.
Then list technical details such as scripts, commands, configs, or analyses.

## 6. Results
Summarize the output:
- what now exists
- what was learned
- what changed relative to before

## 7. Validation performed
List:
- checks run
- tests performed
- whether the relevant gate appears passed or not

## 8. Problems, uncertainty, or risk
Be explicit.
Include:
- unresolved issues
- methodological doubts
- missing metadata
- possible confounds
- anything that might break downstream work

## 9. Required literature support
List any claim, method, or interpretation that still needs peer-reviewed backing.

## 10. Recommended next action
State the single best next step.

## 11. Required controller decisions
List anything the central controller must decide before safe continuation.

## 12. Plain-English summary for context transfer
Write a short paragraph that would allow another agent or chat window to pick up your work without reading all raw files.

## 13. Status flag
Choose one:
- COMPLETE
- PARTIAL
- BLOCKED
- NEEDS DECISION

---

## Style requirements

- No hidden assumptions
- No code-only summaries
- No pretending uncertainty is resolved
- No vague phrases like "it should be fine" without evidence
