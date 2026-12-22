# Branch routing hotspot

Read `/app/scenario.json` for the fixed inputs and candidate strategies.

M0 occupies a separate ingress server in both placements. Count cross-server hops on each chain and average their delay using request probabilities. Report the maximum core allocation for a worker, considering M1, M2 and M3.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"colocated"` and `"isolated"` to objects with these fields. Include `weighted_communication_ms` (number), `peak_worker_cores` (number).
- `preferred` maps each ranked metric to a JSON array of all best candidate IDs, in alphabetical order for ties. Rank `weighted_communication_ms` (lower is better), `peak_worker_cores` (lower is better). Compare each metric independently. Exclude null values from ranking and use an empty array if no candidate remains.

Compare at full precision. Report rounded fractional results with at least six decimal places.
