# Evaluation

## QA

### CUQ

- Normalize model output to a choice token (`A`–`D` or the unique short answer).
- Score = exact match against `gold`.
- Aggregate: accuracy over the CUQ set.

### SAQ

- Prefer exact match with documented tolerance (e.g. absolute / relative error).
- If format varies, use a constrained judge prompt (`prompts/evaluator.md`) with binary correct/incorrect.

### TAQ

- Rubric-based LLM-as-Judge (Appendix-style prompts in `prompts/evaluator.md`).
- Pairwise comparisons → Elo (or Bradley–Terry) ranking across models.
- Always report judge model + prompt version for reproducibility.

## Agent

| Signal | Meaning |
|--------|---------|
| Oracle reward | Task is solvable |
| Agent reward | Model produced a passing artifact |
| `effective_steps` | Count of agent turns with ≥1 non-`mark_task_complete` tool call |

Target (local homework bar): `effective_steps ≥ 15` for `terminus-2` + `gpt-5.5` on hard Agent tasks — this is a **difficulty design** goal, not a paper-wide metric for QA.

Tool: `.cursor/skills/tb-trajectory-analyzer/scripts/inspect_trajectory.py`.

## Anti-patterns

- Gold deployments / plaintext expected CSV inside `environment/`.
- Verifier printing `want=` with full gold rows.
- CUQ stems that restate the correct option verbatim.
