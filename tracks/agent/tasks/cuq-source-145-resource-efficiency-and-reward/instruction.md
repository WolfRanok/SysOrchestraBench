# Review a resource scheduler's experiment

The learned objective penalizes response time and rewards utilization according to per-service weights. Reported efficiency depends on resource type. Determine what the observed scores and the objective actually establish.

Read `/app/scenario.json`. Assess each proposal independently against the given `facts` and select every supported proposal.

Write UTF-8 JSON to `/app/output/answer.json` containing exactly one key, `selected`, with an array of unique proposal IDs. Order is immaterial.
