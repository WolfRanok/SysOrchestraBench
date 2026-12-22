# Review a robust deployment model

The robust model covers uncertain demand vectors in a box and tests QoS over uncertain realizations. The second-stage recourse is considered for the realized demand, not only the nominal vector.

Read `/app/scenario.json`. Assess each proposal independently against the given `facts` and select every supported proposal.

Write UTF-8 JSON to `/app/output/answer.json` containing exactly one key, `selected`, with an array of unique proposal IDs. Order is immaterial.
