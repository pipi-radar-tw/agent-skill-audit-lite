#!/usr/bin/env python3
"""Read-only static pre-check for AI agent skills. Stdlib only, no network.

Usage: python3 audit_lite.py <skill-dir-or-parent> [--json]
Scans SKILL.md + scripts for known risk patterns and prints a report.
It never executes scanned code. A clean result is not a safety guarantee;
it is a triage step before human review.
"""
import json, re, sys
from pathlib import Path

RULES = [
    ("curl-pipe-shell", "high", re.compile(r"curl[^\n|]*\|\s*(sh|bash)")),
    ("eval-exec", "high", re.compile(r"\b(eval|exec)\s*\(")),
    ("unpinned-npx", "medium", re.compile(r"npx\s+(?!-y\s+[\w@/.-]+@[\d])[\w@/.-]+(?![\w@/.-]*@\d)")),
    ("credential-path", "medium", re.compile(r"(\.env\b|id_rsa|\.ssh/|\.aws/|credentials)")),
    ("subprocess", "low", re.compile(r"subprocess\.|os\.system|child_process")),
    ("network-call", "low", re.compile(r"urllib\.request|requests\.|fetch\(|https?://")),
    ("bytecode-shipped", "medium", None),  # file-based rule
]

def scan_skill(d: Path):
    findings = []
    skill_md = d / "SKILL.md"
    if not skill_md.exists():
        return [{"rule": "missing-skill-md", "severity": "medium", "file": str(d), "line": 0}]
    text = skill_md.read_text(errors="ignore")
    if not text.startswith("---") or "name:" not in text[:500] or "description:" not in text[:800]:
        findings.append({"rule": "missing-frontmatter", "severity": "medium",
                         "file": "SKILL.md", "line": 1})
    for p in sorted(d.rglob("*")):
        if p.is_dir():
            continue
        if p.suffix == ".pyc" or "__pycache__" in p.parts:
            findings.append({"rule": "bytecode-shipped", "severity": "medium",
                             "file": str(p.relative_to(d)), "line": 0})
            continue
        if p.suffix not in {".md", ".py", ".sh", ".js", ".mjs", ".ts", ".txt"}:
            continue
        for i, line in enumerate(p.read_text(errors="ignore").splitlines(), 1):
            for name, sev, rx in RULES:
                if rx and rx.search(line):
                    findings.append({"rule": name, "severity": sev,
                                     "file": str(p.relative_to(d)), "line": i})
    return findings

def main():
    if len(sys.argv) < 2:
        print(__doc__); return 2
    root = Path(sys.argv[1]).expanduser()
    skills = [root] if (root / "SKILL.md").exists() else \
        sorted(p.parent for p in root.glob("*/SKILL.md"))
    if not skills:
        print(f"No skills found under {root}"); return 1
    report = {s.name: scan_skill(s) for s in skills}
    if "--json" in sys.argv:
        print(json.dumps(report, indent=2)); return 0
    for name, fs in report.items():
        counts = {s: sum(1 for f in fs if f["severity"] == s)
                  for s in ("high", "medium", "low")}
        print(f"{name}: high={counts['high']} medium={counts['medium']} low={counts['low']}")
        for f in fs:
            if f["severity"] != "low":
                print(f"  [{f['severity']}] {f['rule']} {f['file']}:{f['line']}")
    print("\nTriage only: review high/medium findings by hand before installing.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
