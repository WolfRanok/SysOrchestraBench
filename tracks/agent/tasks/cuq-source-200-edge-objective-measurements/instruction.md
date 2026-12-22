# Review multi-edge performance measurements

An edge service has service rate V divided by computational intensity. Stable M/M/1 waiting delay uses the load ratio. The comparison also measures imbalance over heterogeneous nodes and utilization-dependent power.

Read `/app/scenario.json`. Use its frozen `facts` to assess each entry under `proposals` independently and select every supported proposal.

Write UTF-8 JSON to `/app/output/answer.json` containing exactly one key, `selected`, with an array of unique proposal IDs. Order is immaterial.
