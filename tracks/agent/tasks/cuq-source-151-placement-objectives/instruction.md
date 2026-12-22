# Review placement objective definitions

An edge deployment model normalizes communication cost and resource-imbalance cost before combining them. Its graph gives an aggregate interaction weight per unordered service pair. It spreads that weight uniformly among cross-service replica pairs and multiplies each pair's share by host distance. Resource imbalance is measured across all edge nodes.

Read `/app/scenario.json`. Its `facts` specify the frozen model for this review. Inspect all four entries under `proposals` and select every proposal supported by the model. Evaluate the proposals independently.

Write a UTF-8 JSON object to `/app/output/answer.json` with exactly one key, `selected`. Its value is an array of the chosen proposal IDs. Use the IDs as written. Order is immaterial and duplicates are invalid.
