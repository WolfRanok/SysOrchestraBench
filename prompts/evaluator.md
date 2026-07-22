# Evaluator prompt (SAQ format / TAQ judge)

## SAQ (binary)

Given the question stem, gold answer (with tolerance), and model response,
output only:

```json
{"correct": true|false, "reason": "one short sentence"}
```

Accept numerically equivalent answers within tolerance and trivial formatting differences (extra spaces, trailing zeros) when semantics match.

## TAQ (rubric)

Score each rubric bullet 0 or 1. Then:

```json
{
  "scores": {"bullet_0": 0|1, "...": 0|1},
  "total": <int>,
  "max": <int>,
  "summary": "≤40 words"
}
```

Do not invent requirements outside `judge_rubric`. Prefer substance over style.

## Pairwise Elo (optional)

Given the same TAQ and two anonymized answers A/B, pick the better analysis:

```json
{"winner": "A"|"B"|"tie", "reason": "≤30 words"}
```
