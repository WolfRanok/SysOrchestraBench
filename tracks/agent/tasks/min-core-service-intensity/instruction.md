# Min core service intensity

Read `/app/scenario.json` for the fixed inputs and candidate strategies.

Use the smallest positive integer core allocation per service with utilization strictly below one. Stage delay is the supplied simplified response model 1/(rate*(1-utilization)). Sum delays and inter-host hop. Report maximum per-service intensity and cores in chain order.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"local"` and `"distributed"` to metric objects. Include `response_ms` (number), `max_service_intensity` (number), `cores` (array of numbers).
- `preferred` maps each ranked metric to an array of its best candidate IDs. Include all ties in alphabetical order. Rank `response_ms` (smaller is better), `max_service_intensity` (smaller is better). Exclude null values and use an empty array if no candidate remains.

Compare at full precision. Retain at least six decimal places when rounding fractional results.
