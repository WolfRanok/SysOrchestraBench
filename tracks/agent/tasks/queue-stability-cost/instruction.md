# Queue stability cost

Read `/app/scenario.json` for the fixed inputs and candidate strategies.

Fill each active host with the available five cores. Route the given fractions locally at each host, without inter-host propagation. Report maximum utilization and whether all active queues have utilization below one. Use the reciprocal rate margin for processing delay; report null for an unstable strategy, otherwise give the traffic-weighted response in milliseconds. Compare only finite responses in the delay ranking.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"single"` and `"dual"` to objects with these fields. Include `peak_utilization` (number), `stable` (JSON boolean), `response_ms` (number or null), `hourly_cost_usd` (number).
- `preferred` maps each ranked metric to a JSON array of all best candidate IDs, in alphabetical order for ties. Rank `peak_utilization` (lower is better), `stable` (prefer true), `response_ms` (lower is better), `hourly_cost_usd` (lower is better). Compare each metric independently. Exclude null values from ranking and use an empty array if no candidate remains.

Compare at full precision. Report rounded fractional results with at least six decimal places.
