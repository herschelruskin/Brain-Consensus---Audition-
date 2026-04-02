#!/usr/bin/env python3
from __future__ import annotations

import argparse
from pathlib import Path

from _validation_common import SEVERITY_ERROR, SEVERITY_WARNING, add, load_simple_yaml_list_map, read_text

PREFERRED_PATHS = [
    "docs/CLAIMS_AND_SOURCES.md",
    "docs/22_CLAIMS_AND_SOURCES_TEMPLATE.md",
]

def run(project_root: Path):
    findings = []
    rules = load_simple_yaml_list_map(project_root / "configs" / "validation_rules.yaml")
    claims_path = None
    for rel in PREFERRED_PATHS:
        p = project_root / rel
        if p.exists():
            claims_path = p
            break
    if claims_path is None:
        add(findings, SEVERITY_ERROR, "claims_sources", "No claims/source document found.", "docs/CLAIMS_AND_SOURCES.md")
        return findings
    text = read_text(claims_path)
    lower_text = text.lower()
    for heading in rules.get("required_claims_headings", []):
        if heading.lower() not in lower_text:
            add(findings, SEVERITY_WARNING, "claims_sources", f"Expected claims heading or field missing: {heading}", str(claims_path.relative_to(project_root)))
    if "TODO" in text or "TBD" in text:
        add(findings, SEVERITY_WARNING, "claims_sources", "Claims/source document contains TODO/TBD markers.", str(claims_path.relative_to(project_root)))
    if len(text.strip()) == 0:
        add(findings, SEVERITY_WARNING, "claims_sources", "Claims/source document is empty.", str(claims_path.relative_to(project_root)))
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
