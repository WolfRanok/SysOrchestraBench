# Review a DQN scheduling evaluation

The reward combines response-time and resource terms. DQN approximates Q for a large state/action space. Compare the workload-specific benchmark values and distinguish observations from architecture requirements.

Read `/app/scenario.json`. Assess each proposal independently against the given `facts` and select every supported proposal.

Write UTF-8 JSON to `/app/output/answer.json` containing exactly one key, `selected`, with an array of unique proposal IDs. Order is immaterial.
