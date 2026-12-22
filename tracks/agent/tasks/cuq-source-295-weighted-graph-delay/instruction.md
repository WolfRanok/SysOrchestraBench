# Review the graph-level delay accounting

An Open Jackson model aggregates path delays by chain probabilities. Service rates are fixed per core. The probe uses zero co-located transfer and an inter-host delay proportional to distance. At utilization one, the steady-state queue criterion fails.

Read `/app/scenario.json`. Assess each proposal independently against the given `facts` and select every supported proposal.

Write UTF-8 JSON to `/app/output/answer.json` containing exactly one key, `selected`, with an array of unique proposal IDs. Order is immaterial.
