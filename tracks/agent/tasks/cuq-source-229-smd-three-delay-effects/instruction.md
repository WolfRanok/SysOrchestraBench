# Review symmetric deployment, merging and scaling

SMD models per-core processing, M/M/c waiting, and interprocessor communication. One move co-locates a dependent pair; a different move pools queues of one service. For symmetric paths, compare even routing.

Read `/app/scenario.json`. Assess each proposal independently against the given `facts` and select every supported proposal.

Write UTF-8 JSON to `/app/output/answer.json` containing exactly one key, `selected`, with an array of unique proposal IDs. Order is immaterial.
