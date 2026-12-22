# Review normalized scheduling costs

The DRL4HFC objective combines communication, computation and occupancy variance. A link transferring a positive fixed payload costs payload divided by bandwidth. Compare same-environment and cross-environment placements with all other terms fixed.

Read `/app/scenario.json`. Use its frozen `facts` to assess each entry under `proposals` independently and select every supported proposal.

Write UTF-8 JSON to `/app/output/answer.json` containing exactly one key, `selected`, with an array of unique proposal IDs. Order is immaterial.
