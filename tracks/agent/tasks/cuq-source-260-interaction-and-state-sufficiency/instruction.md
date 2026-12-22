# Review RSDQL placement and state claims

The optimization scores interaction cost and occupancy variance. Inspect the state fields and the model inputs separately. The frozen state description does not itself supply a service interaction graph.

Read `/app/scenario.json`. Assess each proposal independently against the given `facts` and select every supported proposal.

Write UTF-8 JSON to `/app/output/answer.json` containing exactly one key, `selected`, with an array of unique proposal IDs. Order is immaterial.
