#!/usr/bin/env python3
from __future__ import annotations

import argparse
from datetime import datetime
from pathlib import Path

from _validation_common import classify, write_json, write_markdown_report
import check_docs_structure
import check_claims_sources
import check_agent_handoff
import check_gate_compliance

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--project-root", default=".", help="Path to live project repo.")
    parser.add_argument("--handoff", default=None, help="Optional explicit handoff file to validate.")
    args = parser.parse_args()

    project_root = Path(args.project_root).resolve()
    handoff = Path(args.handoff).resolve() if args.handoff else None

    findings = []
    findings.extend(check_docs_structure.run(project_root))
    findings.extend(check_claims_sources.run(project_root))
    findings.extend(check_agent_handoff.run(project_root, handoff))
    findings.extend(check_gate_compliance.run(project_root))

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    result = classify(findings)

    reports_dir = project_root / "docs" / "VALIDATION_REPORTS"
    md_path = reports_dir / f"validation_{timestamp}.md"
    latest_path = reports_dir / "latest_validation.md"
    json_path = reports_dir / f"validation_{timestamp}.json"

    extra = {
        "generated_at": timestamp,
        "project_root": str(project_root),
        "decision": result,
    }

    write_markdown_report(md_path, "Validation Report", findings, extra)
    write_markdown_report(latest_path, "Validation Report (Latest)", findings, extra)
    write_json(json_path, {"metadata": extra, "findings": [f.to_dict() for f in findings]})

    print(f"Decision: {result}")
    print(f"Markdown report: {md_path}")
    print(f"Latest report: {latest_path}")
    print(f"JSON report: {json_path}")

if __name__ == "__main__":
    main()
