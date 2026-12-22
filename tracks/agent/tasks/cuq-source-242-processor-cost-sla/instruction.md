# Review processor cost and request success trade-offs

Cost grows with active processors. A flow succeeds when its mean end-to-end delay is at or below its threshold. Compare the observed plan rows.

Read `/app/scenario.json`. Use its frozen `facts` to assess each entry under `proposals` independently and select every supported proposal.

Write UTF-8 JSON to `/app/output/answer.json` containing exactly one key, `selected`, with an array of unique proposal IDs. Order is immaterial.
