# Contributing

## Dual-track rules

- QA items: validate with `PYTHONPATH=src;. python -m sysorchestra.validate_samples` (Windows: `$env:PYTHONPATH="src"`).
- Agent tasks: live under `tracks/agent/tasks/`; Oracle must pass before claiming solvability.

## Do not commit

- API keys, private judge endpoints with embedded secrets
- Large Harbor `jobs/` dumps unless explicitly requested for a release
- Modifications to upstream reference tasks inside `terminal-bench-3/tasks/` (study read-only)

## Style

- Necessary Chinese comments in project scripts (why/what), English for released QA stems
- Prefer `tracks/agent/...` paths in new docs; `homework/...` remains a compatibility junction
