# Review the two-stage RSPPO pipeline

A scaling heuristic determines minimum replica counts from demand and delay. A sequential placement and routing policy is trained over complete request trajectories.

Read `/app/scenario.json`. Use its frozen `facts` to assess each entry under `proposals` independently and select every supported proposal.

Write UTF-8 JSON to `/app/output/answer.json` containing exactly one key, `selected`, with an array of unique proposal IDs. Order is immaterial.
