# Review a heterogeneous host admission model

CPU and RAM consumption are per replica. Both resources are local to a host and existing allocations count against its budgets.

Read `/app/scenario.json`. Use its frozen `facts` to assess each entry under `proposals` independently and select every supported proposal.

Write UTF-8 JSON to `/app/output/answer.json` containing exactly one key, `selected`, with an array of unique proposal IDs. Order is immaterial.
