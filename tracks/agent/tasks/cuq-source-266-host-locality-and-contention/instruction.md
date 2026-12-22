# Review locality and contention effects

Containers for a service have identical per-instance speed. Compare colocated and distributed hops and the shared capacity reached by merged request streams.

Read `/app/scenario.json`. Use its frozen `facts` to assess each entry under `proposals` independently and select every supported proposal.

Write UTF-8 JSON to `/app/output/answer.json` containing exactly one key, `selected`, with an array of unique proposal IDs. Order is immaterial.
