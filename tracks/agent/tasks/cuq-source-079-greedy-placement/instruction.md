# Review greedy chain placement rules

An adaptive engine places a service chain in order. For the current stage it tests CPU, memory and an M/M/1 instance's ability to handle its incoming traffic. The solver commits the eligible server with the lowest estimated latency for the chain prefix. The link contribution is computed separately from the service queue.

Read `/app/scenario.json`. Its `facts` specify the frozen model for this review. Inspect all four entries under `proposals` and select every proposal supported by the model. Evaluate the proposals independently.

Write a UTF-8 JSON object to `/app/output/answer.json` with exactly one key, `selected`. Its value is an array of the chosen proposal IDs. Use the IDs as written. Order is immaterial and duplicates are invalid.
