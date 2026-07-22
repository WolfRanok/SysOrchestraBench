# Construction pipeline

Aligned with the SysOrchestraBench paper pipeline (simplified for open contribution):

```text
literature / ops notes
        │
        ▼
  distill templates ──► draft CUQ / SAQ / TAQ
        │
        ▼
  AI generate + filter
        │
        ▼
  expert validation (correctness, ambiguity, leak)
        │
        ▼
  schema validate + freeze sample / release sets
```

## For contributors

1. Prefer **new** stems; do not paste copyrighted paper figures as the only content.
2. Avoid answer leakage in public fields (`stem` must not contain the gold letter for CUQ).
3. For SAQ numeric items, state units and rounding.
4. For TAQ, attach a short rubric (`judge_rubric`) listing must-cover points.
5. Run `python -m sysorchestra.validate_samples` before PR.

## Agent task construction

1. Scaffold under `tracks/agent/tasks/<name>/`.
2. Oracle must reach reward 1.0.
3. Agent runs use Harbor + configured model; report integer `effective_steps`.
4. Sync copies to local TB3 only when needed for harness convenience; **authoritative** tree is `tracks/agent/tasks/`.

See also [agent-track.md](agent-track.md).
