# Review the homogeneous queue pooling comparison

Compare independent stable Poisson arrival streams with identical exponential service rates. Pool the servers under one common waiting line. The probe uses two streams of rate 4 and service rate 8 per server.

Read `/app/scenario.json`. Assess each proposal independently against the given `facts` and select every supported proposal.

Write UTF-8 JSON to `/app/output/answer.json` containing exactly one key, `selected`, with an array of unique proposal IDs. Order is immaterial.
