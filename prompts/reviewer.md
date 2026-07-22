# Reviewer prompt (expert / AI filter)

You review a draft SysOrchestraBench QA item for release readiness.

## Checklist

- [ ] Factually correct for the stated assumptions
- [ ] Single unambiguous gold for CUQ / SAQ
- [ ] No answer leakage in `stem` or distractors
- [ ] Difficulty label matches required reasoning depth
- [ ] TAQ rubric is observable (a judge can score it)
- [ ] Not a near-duplicate of another frozen id

## Output

```json
{
  "decision": "accept" | "revise" | "reject",
  "issues": ["..."],
  "suggested_edits": "..."
}
```
