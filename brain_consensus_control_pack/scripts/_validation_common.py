
from __future__ import annotations

import json
import re
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Iterable, List, Dict, Any

SEVERITY_INFO = "INFO"
SEVERITY_WARNING = "WARNING"
SEVERITY_ERROR = "ERROR"

@dataclass
class Finding:
    severity: str
    check: str
    message: str
    path: str | None = None

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)

def add(findings: List[Finding], severity: str, check: str, message: str, path: str | None = None) -> None:
    findings.append(Finding(severity=severity, check=check, message=message, path=path))

def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8") if path.exists() else ""

def load_simple_yaml_list_map(path: Path) -> Dict[str, Any]:
    """
    Minimal parser for the simple YAML used in validation_rules.yaml.
    Supports top-level keys with list values introduced by '- ' lines.
    It is intentionally small to avoid external dependencies.
    """
    data: Dict[str, Any] = {}
    current_key: str | None = None
    for raw_line in read_text(path).splitlines():
        line = raw_line.rstrip()
        if not line or line.lstrip().startswith("#"):
            continue
        if not line.startswith(" ") and line.endswith(":"):
            current_key = line[:-1].strip()
            data[current_key] = []
            continue
        if current_key is not None and line.strip().startswith("- "):
            item = line.strip()[2:].strip()
            if (item.startswith('"') and item.endswith('"')) or (item.startswith("'") and item.endswith("'")):
                item = item[1:-1]
            data[current_key].append(item)
    return data

def ensure_dir(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)

def write_markdown_report(path: Path, title: str, findings: Iterable[Finding], extra: Dict[str, Any] | None = None) -> None:
    ensure_dir(path.parent)
    findings = list(findings)
    counts = {
        SEVERITY_INFO: sum(1 for f in findings if f.severity == SEVERITY_INFO),
        SEVERITY_WARNING: sum(1 for f in findings if f.severity == SEVERITY_WARNING),
        SEVERITY_ERROR: sum(1 for f in findings if f.severity == SEVERITY_ERROR),
    }
    lines = [f"# {title}", "", "## Summary", f"- INFO: {counts[SEVERITY_INFO]}", f"- WARNING: {counts[SEVERITY_WARNING]}", f"- ERROR: {counts[SEVERITY_ERROR]}", ""]
    if extra:
        lines.append("## Metadata")
        for k, v in extra.items():
            lines.append(f"- {k}: {v}")
        lines.append("")
    lines.append("## Findings")
    if not findings:
        lines.append("- No findings.")
    else:
        for f in findings:
            loc = f" (`{f.path}`)" if f.path else ""
            lines.append(f"- **{f.severity}** [{f.check}]{loc}: {f.message}")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")

def write_json(path: Path, obj: Any) -> None:
    ensure_dir(path.parent)
    path.write_text(json.dumps(obj, indent=2), encoding="utf-8")

def latest_agent_summary_path(project_root: Path) -> Path | None:
    summaries = sorted((project_root / "docs" / "AGENT_SUMMARIES").glob("*latest*.md"))
    return summaries[-1] if summaries else None

def classify(findings: Iterable[Finding]) -> str:
    findings = list(findings)
    if any(f.severity == SEVERITY_ERROR for f in findings):
        return "FAIL"
    if any(f.severity == SEVERITY_WARNING for f in findings):
        return "PASS WITH WARNINGS"
    return "PASS"
