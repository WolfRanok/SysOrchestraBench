# Satellite hybrid placement

Read `/app/scenario.json` for the fixed inputs and candidate strategies.

Add processing times, plus transmission and propagation for a cross-satellite hop. Charge each used satellite once per hour. Report total task processing demand assigned to A.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"consolidated"` and `"hybrid"` to metric objects. Include `latency_ms` (number), `hourly_usd` (number), `work_a_bits` (number).
- `preferred` maps each ranked metric to an array of its best candidate IDs. Include all ties in alphabetical order. Rank `latency_ms` (smaller is better), `hourly_usd` (smaller is better), `work_a_bits` (smaller is better). Exclude null values and use an empty array if no candidate remains.

Compare at full precision. Retain at least six decimal places when rounding fractional results.
