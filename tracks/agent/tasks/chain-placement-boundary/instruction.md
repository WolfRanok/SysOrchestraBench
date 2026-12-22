# Chain placement boundary

Read `/app/scenario.json` for the fixed inputs and candidate strategies.

Compute nominal hourly core cost and power. Use reserved cores divided by node capacity as the power-model load. Exclude unused nodes from power; report whether all host reservations fit, and whether every stage has positive rate margin. Report latency only when both checks pass, using reciprocal margins and any inter-host delay. Use null for power of a capacity-infeasible placement.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"colocated"` and `"distributed"` to metric objects. Include `capacity_feasible` (boolean), `queue_stable` (boolean), `response_ms` (number or null), `hourly_cost` (number), `power_w` (number or null).
- `preferred` maps each ranked metric to an array of its best candidate IDs. Include all ties in alphabetical order. Rank `capacity_feasible` (true first), `queue_stable` (true first), `response_ms` (smaller is better), `hourly_cost` (smaller is better), `power_w` (smaller is better). Exclude null values and use an empty array if no candidate remains.

Compare at full precision. Retain at least six decimal places when rounding fractional results.
