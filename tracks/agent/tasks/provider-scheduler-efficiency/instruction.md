# Provider scheduler efficiency

Read `/app/scenario.json` for the fixed inputs and candidate strategies.

Compute scheduling efficiency in percentage points and total monthly operating cost. Use higher scheduling efficiency as the stated qualitative user-experience indicator.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"premium"` and `"budget"` to objects with these fields. Include `efficiency_percent` (number), `monthly_cost_usd` (number).
- `preferred` maps each ranked metric to a JSON array of all best candidate IDs, in alphabetical order for ties. Rank `efficiency_percent` (higher is better), `monthly_cost_usd` (lower is better). Compare each metric independently. Exclude null values from ranking and use an empty array if no candidate remains.

Compare at full precision. Report rounded fractional results with at least six decimal places.
