# Review constraint-gated DRL4HFC rewards

Placement checks nine constraints. Compare invalid and complete trajectories, and assume the final reward is a fixed positive multiplier times one minus normalized cost.

Read `/app/scenario.json`. Use its frozen `facts` to assess each entry under `proposals` independently and select every supported proposal.

Write UTF-8 JSON to `/app/output/answer.json` containing exactly one key, `selected`, with an array of unique proposal IDs. Order is immaterial.
