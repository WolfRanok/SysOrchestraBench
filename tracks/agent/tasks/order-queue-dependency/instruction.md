# Order queue dependency

Read `/app/scenario.json` for the fixed inputs and candidate strategies.

For each stage use the reciprocal service-rate margin. Add the link delay only across hosts. For concentration, report the maximum stages lost by failure of a single host. Losing even one critical stage makes the complete chain unavailable.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"colocated"` and `"distributed"` to metric objects. Include `response_ms` (number), `max_failed_stages` (number), `chain_survives_any_host_loss` (boolean).
- `preferred` maps each ranked metric to an array of its best candidate IDs. Include all ties in alphabetical order. Rank `response_ms` (smaller is better), `max_failed_stages` (smaller is better). Exclude null values and use an empty array if no candidate remains.

Compare at full precision. Retain at least six decimal places when rounding fractional results.
