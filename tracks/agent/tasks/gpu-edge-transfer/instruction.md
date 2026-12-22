# Gpu edge transfer

Read `/app/scenario.json` for the fixed inputs and candidate strategies.

Add stage execution and explicitly include cross-server transfer time, 1000 times payload divided by bandwidth in milliseconds. Report transferred network volume per request as well.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"local"` and `"gpu"` to objects with these fields. Include `latency_ms` (number), `network_mb_per_request` (number).
- `preferred` maps each ranked metric to a JSON array of all best candidate IDs, in alphabetical order for ties. Rank `latency_ms` (lower is better), `network_mb_per_request` (lower is better). Compare each metric independently. Exclude null values from ranking and use an empty array if no candidate remains.

Compare at full precision. Report rounded fractional results with at least six decimal places.
