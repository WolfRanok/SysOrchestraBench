# Review MSD cost and QoS definitions

The source labels the joint model a binary integer linearly constrained quadratic program and reports NP-hardness. Cost includes location-based fees and weighted time/energy operating costs. QoS counts successful threshold events.

Read `/app/scenario.json`. Assess each proposal independently against the given `facts` and select every supported proposal.

Write UTF-8 JSON to `/app/output/answer.json` containing exactly one key, `selected`, with an array of unique proposal IDs. Order is immaterial.
