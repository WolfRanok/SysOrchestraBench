# Review smart-factory provisioning and flow rates

Provisioning ranks extra cores by marginal node-stay delay savings. Service-center capacity equals assigned cores times per-core rate. Incoming traffic sums the routed shares of each preceding flow.

Read `/app/scenario.json`. Use its frozen `facts` to assess each entry under `proposals` independently and select every supported proposal.

Write UTF-8 JSON to `/app/output/answer.json` containing exactly one key, `selected`, with an array of unique proposal IDs. Order is immaterial.
