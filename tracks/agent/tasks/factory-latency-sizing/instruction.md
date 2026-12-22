# Factory latency sizing

Read `/app/scenario.json` for the fixed inputs and candidate strategies.

Find the smallest total number of positive integer cores for two independently served stages. Require positive rate margins and a chain response at most the cap. Per-stage response is the reciprocal of allocated rate minus arrival; include one hop if split. Charge each active host and allocated core. Report maximum number of stages lost when one used host fails.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"distributed"` and `"colocated"` to metric objects. Include `minimum_cores` (number), `hourly_cost` (number), `max_failed_stages` (number).
- `preferred` maps each ranked metric to an array of its best candidate IDs. Include all ties in alphabetical order. Rank `minimum_cores` (smaller is better), `hourly_cost` (smaller is better), `max_failed_stages` (smaller is better). Exclude null values and use an empty array if no candidate remains.

Compare at full precision. Retain at least six decimal places when rounding fractional results.
