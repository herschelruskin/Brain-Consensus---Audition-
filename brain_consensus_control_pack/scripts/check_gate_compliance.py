#!/usr/bin/env python3
from __future__ import annotations

import argparse
from pathlib import Path

from _validation_common import SEVERITY_WARNING, add, read_text

def run(project_root: Path):
    findings = []
    integration = project_root / "docs" / "INTEGRATION_STATUS.md"
    gates = project_root / "docs" / "VALIDATION_GATES.md"
    project_log = project_root / "docs" / "PROJECT_LOG.md"

    if not integration.exists():
        add(findings, "ERROR", "gate_compliance", "Integration status document is missing.", "docs/INTEGRATION_STATUS.md")
        return findings

    integration_text = read_text(integration)
    if "Gate" not in integration_text and "gate" not in integration_text:
        add(findings, SEVERITY_WARNING, "gate_compliance", "Integration status does not appear to mention any gate.", "docs/INTEGRATION_STATUS.md")

    if gates.exists():
        gates_text = read_text(gates)
        for gate_number in range(1, 9):
            token = f"Gate {gate_number}"
            if token not in gates_text and f"Gate {gate_number}." not in gates_text:
                add(findings, SEVERITY_WARNING, "gate_compliance", f"Validation gates document may be missing {token}.", "docs/VALIDATION_GATES.md")

    if project_log.exists():
        log_text = read_text(project_log)
        if "validation" not in log_text.lower():
            add(findings, SEVERITY_WARNING, "gate_compliance", "Project log does not yet reference validation activity.", "docs/PROJECT_LOG.md")

    return findings

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--project-root", default=".")
    args = parser.parse_args()
    findings = run(Path(args.project_root).resolve())
    for f in findings:
        loc = f" ({f.path})" if f.path else ""
        print(f"{f.severity}: {f.check}{loc}: {f.message}")

if __name__ == "__main__":
    main()
