# Agent Skill Audit Lite

A free, read-only static pre-check for AI agent skills (SKILL.md packages).
Stdlib-only Python, no network, never executes the code it scans.

```bash
python3 scripts/audit_lite.py <skill-dir-or-parent-of-skills>
python3 scripts/audit_lite.py <dir> --json
```

It flags patterns worth a human look before you install a skill:
`curl | sh`, `eval`/`exec`, unpinned `npx` references, credential-path
mentions, shipped bytecode (`__pycache__/*.pyc`), and missing SKILL.md
frontmatter (a skill without it may not even be discoverable).

## Honest limits

This is triage, not a verdict. Defensive documentation triggers the same
patterns as attacks (scanning this repo flags its own README), and a clean
scan proves nothing. The value is in the
human read of each high/medium finding: real risk, known risk surface, or
false positive.

Tested 2026-12-15 against 14 real skills: it reproduced the known
unpinned-npx and shipped-bytecode findings from a full audit, caught one
skill missing frontmatter, and flagged a synthetic `curl | sh` + `eval`
fixture as high severity.

## Full audit

Sample reports and paid audit pricing (from US$49):
https://github.com/pipi-radar-tw/agent-skill-audit
Contact: pipi.radar.tw@proton.me

MIT licensed. Disclosure: the maintainer sells the full audit service above.

## After the free pre-check

This tool gives you a read-only first pass. If you are about to list your skill on a marketplace or an awesome list and want the full picture — false-positive adjudication, permission/credential-path review, a prioritized fix list, and a public summary for your listing page — see the pre-listing audit: https://github.com/pipi-radar-tw/agent-skill-audit (single skill US$49, bundle up to 5 US$99, 48-hour delivery). Disclosure: same author as this tool.
