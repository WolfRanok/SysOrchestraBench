# Compare two hourly satellite placements

Read `/app/scenario.json` for the fixed inputs and candidate strategies.

Two one-hour slots start with no running instances. Charge deployment only for positive increases in instance count, and charge maintenance for every running instance each hour. For responsiveness, report additional instances required if hour-two demand immediately returns to its hour-one level. Keep this hypothetical spike outside the cost calculation.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"aggressive"` and `"headroom"` to objects with fields `total_cost_usd` (number), `deployment_cost_usd` (number), `spike_extra_instances` (number).
- `preferred` maps each ranked metric to a JSON array of all best candidate IDs, in alphabetical order for ties. Rank `total_cost_usd` (lower is better), `deployment_cost_usd` (lower is better), `spike_extra_instances` (lower is better). Compare each metric independently.

Compare at full precision. For fractional results keep at least six decimal places when rounding is needed.
