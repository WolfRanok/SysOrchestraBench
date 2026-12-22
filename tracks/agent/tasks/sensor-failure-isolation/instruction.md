# Sensor failure isolation

Read `/app/scenario.json` for the fixed inputs and candidate strategies.

For a standard node use the supplied processing times. On NX processing time is 20 percent lower. Sum processing and cross-host hops, calculate maximum reserved CPU fraction, and report maximum stages lost in one active node failure.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"distributed"` and `"colocated"` to metric objects. Include `response_ms` (number), `peak_cpu` (number), `max_failed_stages` (number).
- `preferred` maps each ranked metric to an array of its best candidate IDs. Include all ties in alphabetical order. Rank `response_ms` (smaller is better), `peak_cpu` (smaller is better), `max_failed_stages` (smaller is better). Exclude null values and use an empty array if no candidate remains.

Compare at full precision. Retain at least six decimal places when rounding fractional results.
