# Control plane capacity cost

Read `/app/scenario.json` for the fixed inputs and candidate strategies.

Use Erlang C. For offer a = arrival / per-core rate, prefix sums a^k/k! for 0 to c-1 and tail is a^c/(c! * (1-a/c)), where c is the stage core count. Wq is tail/(prefix+tail) divided by c times rate minus arrival. Add per-container service time 1/rate to each stage and charge cross-host hops. Report latency and SLA compliance. Charge each active host and container, and calculate power from host idle and per-used-core power. For scalability report spare cores on the host running the first stage.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"hybrid"` and `"standard"` to metric objects. Include `response_ms` (number), `hourly_usd` (number), `power_w` (number), `m1_host_spare_cores` (number), `meets_sla` (boolean).
- `preferred` maps each ranked metric to an array of its best candidate IDs. Include all ties in alphabetical order. Rank `response_ms` (smaller is better), `hourly_usd` (smaller is better), `power_w` (smaller is better), `m1_host_spare_cores` (greater is better), `meets_sla` (true first). Exclude null values and use an empty array if no candidate remains.

Compare at full precision. Retain at least six decimal places when rounding fractional results.
