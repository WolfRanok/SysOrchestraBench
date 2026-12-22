# Prediction buffer cost

Read `/app/scenario.json` for the fixed inputs and candidate strategies.

One strategy provisions the forecast; the conservative strategy adds the stated fixed percentage buffer. Calculate actual core demand at plus and minus the forecast error, and total hourly cost in each case. Charge all allocated cores and add a per-core penalty for positive shortfall only. Treat the error values as fixed scenarios.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"aggressive"` and `"conservative"` to objects with these fields. Include `high_demand_cost` (number), `low_demand_cost` (number).
- `preferred` maps each ranked metric to a JSON array of all best candidate IDs, in alphabetical order for ties. Rank `high_demand_cost` (lower is better), `low_demand_cost` (lower is better). Compare each metric independently. Exclude null values from ranking and use an empty array if no candidate remains.

Compare at full precision. Report rounded fractional results with at least six decimal places.
