#!/usr/bin/env python3
from __future__ import annotations

import argparse
from pathlib import Path

from _validation_common import (
    SEVERITY_ERROR,
    SEVERITY_WARNING,
    add,
    latest_agent_summary_path,
    load_simple_yaml_list_map,
    read_text,
)

def run(project_root: Path, handoff_path: Path | None = None):
    findings = []
    rules = load_simple_yaml_list_map(project_root / "configs" / "validation_rules.yaml")

    if handoff_path is None:
        handoff_path = latest_agent_summary_path(project_root)

    if handoff_path is None or not handoff_path.exists():
        add(findings, SEVERITY_WARNING, "agent_handoff", "No latest agent summary found to validate.", "docs/AGENT_SUMMARIES")
        return findings

    text = read_text(handoff_path)
    for heading in rules.get("required_handoff_headings", []):
        if heading not in text:
            add(findings, SEVERITY_ERROR, "agent_handoff", f"Required handoff heading missing: {heading}", str(handoff_path.relative_to(project_root)))
    if len(text.splitlines()) < 20:
        add(findings, SEVERITY_WARNING, "agent_handoff", "Handoff appears unusually short.", str(handoff_path.relative_to(project_root)))
    if "Status flag" not in text:
        add(findings, SEVERITY_ERROR, "agent_handoff", "Status flag section missing.", str(handoff_path.relative_to(project_root)))
    return findings

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--project-root", default=".")
    parser.add_argument("--handoff", default=None)
    args = parser.parse_args()
    root = Path(args.project_root).resolve()
    handoff = Path(args.handoff).resolve() if args.handoff else None
    findings = run(root, handoff)
    for f in findings:
        loc = f" ({f.path})" if f.path else ""
        print(f"{f.severity}: {f.check}{loc}: {f.message}")

if __name__ == "__main__":
    main()
