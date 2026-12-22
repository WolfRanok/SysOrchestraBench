# Review RDMP feasibility and policy roles

The LLM with retrieval and reasoning support generates DDPG implementation code. Accepted plans must respect physical CPU and service stability; DDPG is used as a heuristic. Check the boundary deployment in the probe.

Read `/app/scenario.json`. Assess each proposal independently against the given `facts` and select every supported proposal.

Write UTF-8 JSON to `/app/output/answer.json` containing exactly one key, `selected`, with an array of unique proposal IDs. Order is immaterial.
