# Review weighted probabilistic routing

PORA mixes two normalized scores between a precursor and each successor instance: reciprocal host-to-host delay and cores assigned to the successor. Alpha is the coefficient on the delay term in the convex combination. In the frozen study comparison, the best reported overall setting is 0.2.

Read `/app/scenario.json`. Its `facts` specify the frozen model for this review. Inspect all four entries under `proposals` and select every proposal supported by the model. Evaluate the proposals independently.

Write a UTF-8 JSON object to `/app/output/answer.json` with exactly one key, `selected`. Its value is an array of the chosen proposal IDs. Use the IDs as written. Order is immaterial and duplicates are invalid.
