# Processor chain fault cost

Read `/app/scenario.json` for the fixed inputs and candidate strategies.

Use Erlang C. For offer a = arrival / per-core rate, prefix sums a^k/k! for 0 to c-1 and tail is a^c/(c! * (1-a/c)), where c is the stage core count. Wq is tail/(prefix+tail) divided by c times rate minus arrival. Add 1/rate to each stage and the hop only between processors. Compute hourly processor and container charges. For fault isolation report the maximum stages lost on a single used host failure. Report whether latency meets the stated target.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"colocated"` and `"dedicated"` to metric objects. Include `response_ms` (number), `hourly_cost` (number), `max_failed_stages` (number), `meets_sla` (boolean).
- `preferred` maps each ranked metric to an array of its best candidate IDs. Include all ties in alphabetical order. Rank `response_ms` (smaller is better), `hourly_cost` (smaller is better), `max_failed_stages` (smaller is better), `meets_sla` (true first). Exclude null values and use an empty array if no candidate remains.

Compare at full precision. Retain at least six decimal places when rounding fractional results.
