# Review a factory orchestration design brief

Factory service chains are sequential and contain frequent exchanges. The design under review uses CDRA/MA-OP, a queueing model and constrained fine-grained placement and routing.

Read `/app/scenario.json`. Use its frozen `facts` to assess each entry under `proposals` independently and select every supported proposal.

Write UTF-8 JSON to `/app/output/answer.json` containing exactly one key, `selected`, with an array of unique proposal IDs. Order is immaterial.
