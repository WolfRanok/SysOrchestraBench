# Compare daily placement costs and network delay

Read `/app/scenario.json` for the fixed inputs and candidate strategies.

Charge the daily rate once for each service on its chosen host. Communication delay is zero when co-located and otherwise equals the inter-node delay.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"cost_focused"` and `"hybrid"` to objects with fields `daily_cost_usd` (number), `communication_ms` (number).
- `preferred` maps each ranked metric to a JSON array of all best candidate IDs, in alphabetical order for ties. Rank `daily_cost_usd` (lower is better), `communication_ms` (lower is better). Compare each metric independently.

Compare at full precision. For fractional results keep at least six decimal places when rounding is needed.
