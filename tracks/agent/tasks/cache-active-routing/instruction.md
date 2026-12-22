# Cache active routing

Read `/app/scenario.json` for the fixed inputs and candidate strategies.

For each active instance use the M/M/1 delay with its assigned traffic rate. Report the traffic-weighted delay in milliseconds and the number of instances receiving traffic.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"balanced"` and `"active_passive"` to objects with these fields. Include `response_ms` (number), `active_instances` (number).
- `preferred` maps each ranked metric to a JSON array of all best candidate IDs, in alphabetical order for ties. Rank `response_ms` (lower is better), `active_instances` (lower is better). Compare each metric independently. Exclude null values from ranking and use an empty array if no candidate remains.

Compare at full precision. Report rounded fractional results with at least six decimal places.
