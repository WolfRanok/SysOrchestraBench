# Agent track

Executable microservice / systems tasks evaluated with Harbor (local `terminal-bench-3` checkout).

## Authoritative paths

| Role | Path |
|------|------|
| Tasks | `tracks/agent/tasks/<name>/` |
| Generators | `tracks/agent/scripts/` |
| Local tee logs | `tracks/agent/logs/` |
| Submission zips | `tracks/agent/submissions/` |

Compat: `homework/*` are Windows directory junctions to the same trees. Prefer `tracks/agent/...` in new docs; old scripts importing `HOMEWORK_TASKS` from `env.py` still work.

## Current tasks

| Task | Status | Notes |
|------|--------|-------|
| `edge-ms-delay-sla` | Active | Edge placement; delay + load SLA; dual stage; Agent `effective_steps=16` on v4b |
| `broken-daily-revenue` | Archived | Debug-repair ETL; strong agents finish in few steps — kept as reference |

## Workflow

1. Edit under `tracks/agent/tasks/<name>/`.
2. LF-fix all `.sh` (`check_lf.py --fix`).
3. Oracle → Agent (runner skill); analyze trajectory; harden only after confirmation.
4. Do not delete verifier artifacts under job logs needed for submission.

## Skills

- `tb-harbor-runner` — run / LF / summarize
- `tb-trajectory-analyzer` — diagnose difficulty (no edits)
- `tb-task-hardener` — apply hardenings + sync TB3 copy
