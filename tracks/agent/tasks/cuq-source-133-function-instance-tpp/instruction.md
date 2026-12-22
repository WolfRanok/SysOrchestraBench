# Review a traveling purchaser formulation

A request must execute f1 then f2 then f3. Candidate devices a and b permit the chain to revisit a. The optimization minimizes link plus device energy subject to a completion deadline.

Read `/app/scenario.json`. Use its frozen `facts` to assess each entry under `proposals` independently and select every supported proposal.

Write UTF-8 JSON to `/app/output/answer.json` containing exactly one key, `selected`, with an array of unique proposal IDs. Order is immaterial.
