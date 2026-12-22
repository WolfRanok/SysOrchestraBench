# Review an active versus idle host comparison

Both candidate hosts meet the deadline and use the same hardware, transfer energy and execution duration. Overall energy charges all device energy; marginal energy charges full device energy for an idle host or incremental dynamic energy for an active host.

Read `/app/scenario.json`. Assess each proposal independently against the given `facts` and select every supported proposal.

Write UTF-8 JSON to `/app/output/answer.json` containing exactly one key, `selected`, with an array of unique proposal IDs. Order is immaterial.
