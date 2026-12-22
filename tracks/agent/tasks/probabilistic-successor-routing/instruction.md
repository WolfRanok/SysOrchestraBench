# Probabilistic successor routing

Read `/app/scenario.json` for the fixed inputs and candidate strategies.

Normalize the reciprocal link delays and the core counts separately. For each successor, mix its normalized inverse delay with its normalized core count using the given latency weight and its complement. The first entry is s1 and the second is s2.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"latency_focused"` and `"resource_aware"` to objects with these fields. Include `prob_s1` (number), `prob_s2` (number).
- `preferred` maps each ranked metric to a JSON array of all best candidate IDs, in alphabetical order for ties. Rank `prob_s1` (higher is better), `prob_s2` (higher is better). Compare each metric independently. Exclude null values from ranking and use an empty array if no candidate remains.

Compare at full precision. Report rounded fractional results with at least six decimal places.
