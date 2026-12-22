# Edge sla unit audit

Read `/app/scenario.json` for the fixed inputs and candidate strategies.

Each row is a distinct equal-traffic instance pair, including repeated host pairs. Per-stage M/M/1 response is reciprocal capacity margin. Adjacent node IDs differ by one. Convert the payload from MB to Mbit for transmission. Report average path latency and whether it is at most the cap. For the node load proxy, add every hosted instance's utilization to the supplied background at that node, then compute population variance across all five nodes.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"clustered"` and `"spread"` to objects with these fields. Include `mean_latency_ms` (number), `meets_cap` (JSON boolean), `node_load_variance` (number).
- `preferred` maps each ranked metric to a JSON array of all best candidate IDs, in alphabetical order for ties. Rank `mean_latency_ms` (lower is better), `meets_cap` (prefer true), `node_load_variance` (lower is better). Compare each metric independently. Exclude null values from ranking and use an empty array if no candidate remains.

Compare at full precision. Report rounded fractional results with at least six decimal places.
