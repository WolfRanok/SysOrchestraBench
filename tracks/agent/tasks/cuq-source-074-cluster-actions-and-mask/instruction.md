# Review multi-cluster action and reward rules

The latency-aware environment stores one Deploy-all action for each cluster, plus Spread and Reject. Inspect the capacity mask and determine which reward claims the environment contract supports.

Read `/app/scenario.json`. Assess each proposal independently against the given `facts` and select every supported proposal.

Write UTF-8 JSON to `/app/output/answer.json` containing exactly one key, `selected`, with an array of unique proposal IDs. Order is immaterial.
