# Review an adaptive deployment wiring diagram

The Resource Monitor sends host and network telemetry to the Adaptive Engine, which carries current assignments and invokes its Solver after a detected or predicted SLA violation. Compare supported operational consequences.

Read `/app/scenario.json`. Assess each proposal independently against the given `facts` and select every supported proposal.

Write UTF-8 JSON to `/app/output/answer.json` containing exactly one key, `selected`, with an array of unique proposal IDs. Order is immaterial.
