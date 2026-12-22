# Review hybrid scheduling checks

A BQP scheduler places each container instance on a capable node. Feasibility uses bandwidth budgets between distinct nodes in the same environment and across environments. The Fog and Cloud providers specify CPU and memory occupancy thresholds. Capacity and occupancy checks both apply locally on the hosting node.

Read `/app/scenario.json`. Its `facts` specify the frozen model for this review. Inspect all four entries under `proposals` and select every proposal supported by the model. Evaluate the proposals independently.

Write a UTF-8 JSON object to `/app/output/answer.json` with exactly one key, `selected`. Its value is an array of the chosen proposal IDs. Use the IDs as written. Order is immaterial and duplicates are invalid.
