# Review an integer placement model

The ILP selects one device per service, minimizes summed chain latency, and requires approved locations and resource feasibility. Evaluate what follows from the constraints as supplied.

Read `/app/scenario.json`. Assess each proposal independently against the given `facts` and select every supported proposal.

Write UTF-8 JSON to `/app/output/answer.json` containing exactly one key, `selected`, with an array of unique proposal IDs. Order is immaterial.
