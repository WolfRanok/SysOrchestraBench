# Review the dynamic-edge MMDRP proposal

The edge model uses heterogeneous nodes and service chains with time-varying Poisson demand. RSPPO learns joint placement and forwarding decisions.

Read `/app/scenario.json`. Assess each proposal independently against the given `facts` and select every supported proposal.

Write UTF-8 JSON to `/app/output/answer.json` containing exactly one key, `selected`, with an array of unique proposal IDs. Order is immaterial.
