# Redundant chain power

Read `/app/scenario.json` for the fixed inputs and candidate strategies.

Each path has a traffic fraction, ordered hosts, and instance counts. Sum stage response times using reciprocal rate margin, then add cross-host hops. Report traffic-weighted response. An instance consumes one core; sum both servers' idle plus utilization-dependent power and report peak utilization.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"specialized"` and `"redundant"` to metric objects. Include `mean_response_ms` (number), `power_w` (number), `peak_cpu` (number).
- `preferred` maps each ranked metric to an array of its best candidate IDs. Include all ties in alphabetical order. Rank `mean_response_ms` (smaller is better), `power_w` (smaller is better), `peak_cpu` (smaller is better). Exclude null values and use an empty array if no candidate remains.

Compare at full precision. Retain at least six decimal places when rounding fractional results.
