---
name: agent-skill-audit-lite
description: Read-only static pre-check of an AI agent skill before installing it. Use when evaluating a third-party SKILL.md package for curl-pipe-shell, eval/exec, unpinned npx, credential paths, shipped bytecode, or missing frontmatter.
---

# Agent Skill Audit Lite

Run `python3 scripts/audit_lite.py <skill-dir>` before installing any
third-party skill. Never execute scanned code during the check.
Review every high/medium finding by hand and classify it as real risk,
known risk surface, or false positive before deciding to install.
A clean scan is triage, not a safety guarantee.
