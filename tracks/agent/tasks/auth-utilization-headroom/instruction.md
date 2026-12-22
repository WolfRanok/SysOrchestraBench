# Compare minimal cores with symmetric scaling

Read `/app/scenario.json` for the fixed inputs and the candidate strategies.

A cloud gaming authentication service compares minimum provisioning with a fixed symmetric deployment. For minimum provisioning, use the smallest positive integer core count whose combined service rate is strictly greater than the arrival rate and whose utilization is strictly below the target. For each deployment report core count and utilization as a fraction. Lower utilization gives more headroom.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"minimal"` and `"symmetric"` to metric objects. Include `cores` (number), `utilization` (number).
- `preferred` maps each ranked metric to a JSON array of its best candidate IDs, in alphabetical order for ties. Rank `cores` (lower is better), `utilization` (lower is better). Compare the metrics independently.

Compare at full precision. For reported fractional results keep at least six decimal places when rounding is needed.
