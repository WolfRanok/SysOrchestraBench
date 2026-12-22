# Compare fog and cloud process costs

Read `/app/scenario.json` for the fixed inputs and the candidate strategies.

The process ingests a location batch and writes it to a database. For each service, divide its instruction count by the product of its host's MIPS and core count. Sum these computation times. Transfer time is the payload divided by the local bandwidth when co-located, or by the fog link bandwidth otherwise. Hourly cost charges each used host once.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"fog"` and `"cloud"` to metric objects. Include `computation_s` (number), `communication_s` (number), `hourly_cost_usd` (number).
- `preferred` maps each ranked metric to a JSON array of its best candidate IDs, in alphabetical order for ties. Rank `computation_s` (lower is better), `communication_s` (lower is better), `hourly_cost_usd` (lower is better). Compare the metrics independently.

Compare at full precision. For reported fractional results keep at least six decimal places when rounding is needed.
