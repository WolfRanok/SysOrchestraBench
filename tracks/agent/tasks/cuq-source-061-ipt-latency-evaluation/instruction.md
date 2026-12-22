# Review edge placement evaluation mechanisms

Round-robin IPT ranks nodes and communities by processing capability; Greedy Latency ranks by average link latency. Compare the observed results and the placement explanation given for them.

Read `/app/scenario.json`. Assess each proposal independently against the given `facts` and select every supported proposal.

Write UTF-8 JSON to `/app/output/answer.json` containing exactly one key, `selected`, with an array of unique proposal IDs. Order is immaterial.
