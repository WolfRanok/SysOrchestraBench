# Task taxonomy

## QA track

| Type | Answer form | Scoring |
|------|-------------|---------|
| **CUQ** | Single choice letter or unique short token | Exact match |
| **SAQ** | Number / short structured string | Exact or tolerance; optional judge for format |
| **TAQ** | Free-form analysis | LLM-as-Judge rubric + pairwise Elo |

Each QA item should declare:

- `id`, `type`, `topic`, `difficulty`
- `stem` (question text; English preferred for release)
- `choices` (CUQ only)
- `gold` / `gold_rationale` (kept out of public test prompts when evaluating)
- `source` (paper / synthetic / expert; no private keys)

## Agent track

Harbor-style directory:

- `instruction.md` — symptom / goal oriented (English + required timeout suffix if applicable)
- `environment/` — exam room (no `solution/`, no plaintext gold)
- `solution/` — Oracle only
- `tests/` — separate verifier
- `task.toml` — timeouts, artifacts, `environment_mode`

Difficulty signals for agents: staged unlocks, dual constraints, opaque engines, feedback that reveals the next failure only after fixing the previous one.

## Topic tags (shared)

Suggested tags: `placement`, `routing`, `autoscaling`, `sla-latency`, `sla-load`, `reliability`, `observability`, `edge-mec`, `consistency`, `capacity-planning`.
