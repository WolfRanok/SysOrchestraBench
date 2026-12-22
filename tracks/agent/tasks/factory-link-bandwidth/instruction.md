# Factory link bandwidth

Read `/app/scenario.json` for the fixed inputs and candidate strategies.

Each of the two services has M/M/1 response time equal to the reciprocal rate margin. Add propagation only across nodes. Deduct bandwidth only when the inter-node link is used. Hosts differ when the two stages are fault-isolated, meaning a host failure does not directly remove both stages.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"colocated"` and `"distributed"` to objects with these fields. Include `response_ms` (number), `remaining_link_mbps` (number), `stages_isolated` (JSON boolean).
- `preferred` maps each ranked metric to a JSON array of all best candidate IDs, in alphabetical order for ties. Rank `response_ms` (lower is better), `remaining_link_mbps` (higher is better), `stages_isolated` (prefer true). Compare each metric independently. Exclude null values from ranking and use an empty array if no candidate remains.

Compare at full precision. Report rounded fractional results with at least six decimal places.
