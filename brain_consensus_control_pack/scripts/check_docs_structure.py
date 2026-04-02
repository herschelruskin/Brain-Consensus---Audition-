#!/usr/bin/env python3
from __future__ import annotations

import argparse
from pathlib import Path

from _validation_common import (
    SEVERITY_ERROR,
    SEVERITY_WARNING,
    add,
    load_simple_yaml_list_map,
    read_text,
)

def run(project_root: Path):
    findings = []
    rules = load_simple_yaml_list_map(project_root / "configs" / "validation_rules.yaml")

    for rel in rules.get("required_directories", []):
        path = project_root / rel
        if not path.exists() or not path.is_dir():
            add(findings, SEVERITY_ERROR, "docs_structure", "Required directory is missing.", rel)

    for rel in rules.get("required_docs", []):
        path = project_root / rel
        if not path.exists():
            add(findings, SEVERITY_ERROR, "docs_structure", "Required document is missing.", rel)
        else:
            text = read_text(path).strip()
            if len(text) == 0:
                add(findings, SEVERITY_WARNING, "docs_structure", "Document exists but is empty.", rel)

    for rel in rules.get("required_scripts", []):
        path = project_root / rel
        if not path.exists():
            add(findings, SEVERITY_ERROR, "docs_structure", "Required script is missing.", rel)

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
