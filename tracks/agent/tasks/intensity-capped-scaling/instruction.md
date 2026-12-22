# Compare proportional and utilization-capped scaling

Read `/app/scenario.json` for the fixed inputs and candidate strategies.

Proportional scaling adds the ceiling of the fractional traffic increase times the old core count. Intensity-capped scaling uses the minimum integer number of cores with new arrival rate divided by total service capacity at or below the cap. Compute added cores, final utilization and total cores.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"proportional"` and `"intensity_capped"` to objects with fields `added_cores` (number), `utilization` (number), `total_cores` (number).
- `preferred` maps each ranked metric to a JSON array of all best candidate IDs, in alphabetical order for ties. Rank `added_cores` (lower is better), `utilization` (lower is better), `total_cores` (lower is better). Compare each metric independently.

Compare at full precision. For fractional results keep at least six decimal places when rounding is needed.
