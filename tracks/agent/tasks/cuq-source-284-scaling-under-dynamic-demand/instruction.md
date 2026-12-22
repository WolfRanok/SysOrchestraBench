# Review fixed versus dynamic plans in MEC

FMDS responds to detected traffic changes with instance-count adjustments. A fixed plan misses the upper latency bound at a peak and keeps expensive surplus capacity during a lull.

Read `/app/scenario.json`. Assess each proposal independently against the given `facts` and select every supported proposal.

Write UTF-8 JSON to `/app/output/answer.json` containing exactly one key, `selected`, with an array of unique proposal IDs. Order is immaterial.
