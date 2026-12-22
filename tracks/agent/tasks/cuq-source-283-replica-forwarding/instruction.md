# Review replica-proportional forwarding at A

RRS allocates each forwarding probability in proportion to the target service's replica count among reachable servers. The next service after m1 is m2. m1 finished on server A. Both B and C are eligible reachable destinations for m2. The deployment is an input to this routing calculation.

Read `/app/scenario.json`. Its `facts` specify the frozen model for this review. Inspect all four entries under `proposals` and select every proposal supported by the model. Evaluate the proposals independently.

Write a UTF-8 JSON object to `/app/output/answer.json` with exactly one key, `selected`. Its value is an array of the chosen proposal IDs. Use the IDs as written. Order is immaterial and duplicates are invalid.
