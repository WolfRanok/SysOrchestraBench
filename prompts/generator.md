# Generator prompt (QA draft)

You are writing **SysOrchestraBench** questions about microservice orchestration
(placement, routing, autoscaling, SLA, edge/MEC, reliability, consistency).

## Output

Return **one JSON object** matching the project schema (`type` ∈ CUQ | SAQ | TAQ).

## Rules

1. Stem in clear English; no spoilers of the gold answer.
2. CUQ: exactly one correct choice; distractors must be plausible but wrong.
3. SAQ: specify units and rounding; gold must be uniquely recoverable.
4. TAQ: include `judge_rubric` with 3–6 must-cover analytical points; do not demand a single “correct opinion”.
5. Prefer scenario-grounded stems over trivia definitions.
6. Set `source` to `synthetic` unless faithfully distilled (then `literature-distill`).

## Topics to cover over a batch

placement, routing, sla-latency, sla-load, autoscaling, edge-mec, reliability, capacity-planning, consistency, observability.
