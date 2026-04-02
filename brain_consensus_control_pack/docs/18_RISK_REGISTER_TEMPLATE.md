# 18. RISK REGISTER TEMPLATE

| Risk ID | Risk | Type | Severity | Likelihood | Owner | Mitigation | Status |
|---|---|---|---|---|---|---|---|
| R-001 | Context loss across agents or windows | Process | High | High | Controller | Mandatory summaries, logs, handoff template, master docs | Open |
| R-002 | Foundational claims not backed by peer-reviewed sources | Scientific | High | Medium | Evidence Agent | Claims tracker and review cadence | Open |
| R-003 | Over-parallelization leads to incoherent pipeline | Process | High | Medium | Controller | Limit active build agents | Open |
| R-004 | Cross-dataset harmonization introduces hidden bias | Data | High | High | Harmonization Agent | Preserve provenance, direct-vs-proxy flags, issue log | Open |
| R-005 | Preprocessing inconsistencies corrupt downstream comparison | Technical | High | Medium | Preprocessing Agent | Frozen configs, pilot runs, gate checks | Open |
| R-006 | Connectivity outputs not comparable across datasets | Technical | High | Medium | Connectivity Agent | Canonical schema, comparability tracking | Open |
| R-007 | Consensus model overinterpreted as true ground truth | Scientific | Medium | Medium | Controller + Evidence Agent | Careful terminology and literature-backed framing | Open |
| R-008 | Visualization overstates certainty | Communication | Medium | Medium | Visualization Lead | Uncertainty-aware plotting conventions | Open |
| R-009 | Pipeline becomes too rigid for future features/models | Architecture | Medium | Medium | Controller | Config-driven modular design | Open |
| R-010 | Video ambitions outpace data representation stability | Process | Medium | Medium | Controller | Static-first visualization roadmap | Open |
