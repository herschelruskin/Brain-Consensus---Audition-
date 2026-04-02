#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import shutil
from pathlib import Path

CONTROL_TO_LIVE_DOCS = {
    "docs/20_MASTER_PLAN_TEMPLATE.md": "docs/MASTER_PLAN.md",
    "docs/21_PROJECT_LOG_TEMPLATE.md": "docs/PROJECT_LOG.md",
    "docs/22_CLAIMS_AND_SOURCES_TEMPLATE.md": "docs/CLAIMS_AND_SOURCES.md",
    "docs/23_KNOWN_ISSUES_TEMPLATE.md": "docs/KNOWN_ISSUES.md",
    "docs/24_INTEGRATION_STATUS_TEMPLATE.md": "docs/INTEGRATION_STATUS.md",
    "docs/26_DATASET_REGISTRY_TEMPLATE.csv": "docs/DATASET_REGISTRY.csv",
    "docs/17_VISUALIZATION_AND_VIDEO_ROADMAP.md": "docs/VISUALIZATION_ROADMAP.md",
    "docs/03_VALIDATION_GATES.md": "docs/VALIDATION_GATES.md",
    "docs/29_VALIDATION_RUNBOOK.md": "docs/VALIDATION_RUNBOOK.md",
    "docs/18_RISK_REGISTER_TEMPLATE.md": "docs/RISK_REGISTER.md",
    "docs/19_DECISION_LOG_TEMPLATE.md": "docs/DECISION_LOG.md",
    "docs/01_PROJECT_CHARTER_AND_SCOPE.md": "docs/PROJECT_SCOPE.md",
}

LIVE_DIRS = [
    "docs",
    "docs/VALIDATION_REPORTS",
    "docs/AGENT_SUMMARIES",
    "docs/templates",
    "configs",
    "data_raw",
    "data_bids",
    "data_intermediate",
    "data_processed",
    "notebooks",
    "src/acquisition",
    "src/harmonization",
    "src/preprocessing",
    "src/connectivity",
    "src/consensus",
    "src/comparison",
    "src/ml",
    "src/visualization",
    "src/utils",
    "scripts",
    "tests",
    "outputs/tables",
    "outputs/figures",
    "outputs/frames",
    "outputs/videos",
    "outputs/reports",
]

SCRIPT_FILES = [
    "scripts/bootstrap_repo.py",
    "scripts/run_validation.py",
    "scripts/check_docs_structure.py",
    "scripts/check_claims_sources.py",
    "scripts/check_agent_handoff.py",
    "scripts/check_gate_compliance.py",
    "scripts/_validation_common.py",
]

def ensure(path: Path):
    path.mkdir(parents=True, exist_ok=True)

def copy_file(src_root: Path, dst_root: Path, src_rel: str, dst_rel: str):
    src = src_root / src_rel
    dst = dst_root / dst_rel
    ensure(dst.parent)
    shutil.copy2(src, dst)

def main():
    parser = argparse.ArgumentParser(description="Bootstrap a live project repo from the control pack.")
    parser.add_argument("--control-pack-root", default=".", help="Path to the control pack.")
    parser.add_argument("--target-root", required=True, help="Path to the live project repo to create.")
    parser.add_argument("--force", action="store_true", help="Allow bootstrap into an existing directory.")
    args = parser.parse_args()

    control_root = Path(args.control_pack_root).resolve()
    target_root = Path(args.target_root).resolve()

    if target_root.exists() and any(target_root.iterdir()) and not args.force:
        raise SystemExit("Target root exists and is not empty. Use --force to continue.")

    ensure(target_root)
    for rel in LIVE_DIRS:
        ensure(target_root / rel)

    # Copy live docs from templates/support docs.
    for src_rel, dst_rel in CONTROL_TO_LIVE_DOCS.items():
        copy_file(control_root, target_root, src_rel, dst_rel)

    # Copy scripts and validator config.
    for rel in SCRIPT_FILES:
        copy_file(control_root, target_root, rel, rel)
    copy_file(control_root, target_root, "configs/validation_rules.yaml", "configs/validation_rules.yaml")

    # Copy stable reference docs into docs/templates for local access.
    for rel in [
        "docs/04_AGENT_HANDOFF_TEMPLATE.md",
        "docs/25_AGENT_SUMMARY_TEMPLATE.md",
        "docs/32_VALIDATION_REPORT_TEMPLATE.md",
    ]:
        name = Path(rel).name
        copy_file(control_root, target_root, rel, f"docs/templates/{name}")

    # Create bootstrap docs.
    (target_root / "README.md").write_text(
        "# Brain Consensus Project (Live Repo)\n\n"
        "This repo was bootstrapped from the control pack. See docs/BOOTSTRAP_REPORT.md for the initial setup summary.\n",
        encoding="utf-8",
    )
    (target_root / "docs" / "BOOTSTRAP_REPORT.md").write_text(
        "# Bootstrap Report\n\n"
        "This live repo was initialized from the control pack.\n\n"
        "## Created directories\n"
        + "\n".join([f"- `{d}`" for d in LIVE_DIRS])
        + "\n\n## Seeded live docs\n"
        + "\n".join([f"- `{dst}` (from `{src}`)" for src, dst in CONTROL_TO_LIVE_DOCS.items()])
        + "\n\n## Seeded scripts/config\n"
        + "\n".join([f"- `{rel}`" for rel in SCRIPT_FILES + ["configs/validation_rules.yaml"]])
        + "\n\n## Next step\n- Run `python scripts/run_validation.py --project-root .` from the live repo.\n",
        encoding="utf-8",
    )
    (target_root / "docs" / "REPO_STRUCTURE.md").write_text(
        "# Repo Structure\n\nSee docs/VALIDATION_RUNBOOK.md and docs/VISUALIZATION_ROADMAP.md for operational guidance.\n",
        encoding="utf-8",
    )
    (target_root / "docs" / "INITIALIZATION_CHECKLIST.md").write_text(
        "# Initialization Checklist\n\nUse the Agent 00 checklist from the control pack to verify readiness.\n",
        encoding="utf-8",
    )

    # Seed a standards-compliant Agent 00 summary.
    (target_root / "docs" / "AGENT_SUMMARIES" / "agent_00_latest.md").write_text(
        "## 1. Objective\n"
        "Bootstrap the live repo and initialize the canonical documentation/control structure.\n\n"
        "## 2. Scope boundaries\n"
        "Created repo structure, seeded live docs, and copied validator/config helpers. Did not perform dataset selection or scientific analysis.\n\n"
        "## 3. Files read\n"
        "- Control-pack templates and support docs used by bootstrap_repo.py.\n\n"
        "## 4. Files created or updated\n"
        "- Live project directories\n"
        "- Canonical live docs\n"
        "- Validator scripts and config\n"
        "- Bootstrap docs\n"
        "- Agent 00 latest summary\n\n"
        "## 5. Methods used\n"
        "Programmatic bootstrap from control-pack templates into a live repo skeleton.\n\n"
        "## 6. Results\n"
        "A live repo structure now exists with canonical docs, validator helpers, and bootstrap artifacts.\n\n"
        "## 7. Validation performed\n"
        "Initial structure and file seeding completed. Run scripts/run_validation.py for full validation.\n\n"
        "## 8. Problems, uncertainty, or risk\n"
        "The repo is initialized, but downstream scientific and dataset-specific work has not yet begun.\n\n"
        "## 9. Required literature support\n"
        "None for pure bootstrap, beyond later validation of scientific assumptions by Agent 08.\n\n"
        "## 10. Recommended next action\n"
        "Run the external validator and then begin Agent 01, Agent 08, and Agent 02.\n\n"
        "## 11. Required controller decisions\n"
        "Confirm the live repo location and approve the first active agents.\n\n"
        "## 12. Plain-English summary for context transfer\n"
        "The repo has been bootstrapped from the control pack into a live working structure. Core docs, validator helpers, and reporting folders now exist, so downstream agents can work inside a consistent framework.\n\n"
        "## 13. Status flag\n"
        "COMPLETE\n",
        encoding="utf-8",
    )

    # Seed the project log and integration status with validation-aware language.
    project_log = target_root / "docs" / "PROJECT_LOG.md"
    if project_log.exists():
        project_log.write_text(project_log.read_text(encoding="utf-8") + "\n\n## Bootstrap note\nInitial repo bootstrap completed. Validation should be run before downstream work is accepted.\n", encoding="utf-8")
    integration_status = target_root / "docs" / "INTEGRATION_STATUS.md"
    if integration_status.exists():
        integration_status.write_text(integration_status.read_text(encoding="utf-8") + "\n\n## Current gate context\nBootstrap completed. Next expected validation focus: Gate 1 readiness and overall structural validation.\n", encoding="utf-8")

    print(f"Bootstrapped live repo at: {target_root}")

if __name__ == "__main__":
    main()
