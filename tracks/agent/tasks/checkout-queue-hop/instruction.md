# Checkout queue hop

Read `/app/scenario.json` for the fixed inputs and candidate strategies.

Use Erlang C. For offer a = arrival / per-core rate, prefix sums a^k/k! for 0 to c-1 and tail is a^c/(c! * (1-a/c)), where c is the stage core count. Wq is tail/(prefix+tail) divided by c times rate minus arrival. For each route sum both stages' processing and queuing plus any cross-processor hop. Report traffic-weighted mean, inter-processor calls per second and the highest M2 service intensity.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"dedicated"` and `"split"` to metric objects. Include `mean_response_ms` (number), `cross_calls_rps` (number), `m2_peak_intensity` (number).
- `preferred` maps each ranked metric to an array of its best candidate IDs. Include all ties in alphabetical order. Rank `mean_response_ms` (smaller is better), `cross_calls_rps` (smaller is better), `m2_peak_intensity` (smaller is better). Exclude null values and use an empty array if no candidate remains.

Compare at full precision. Retain at least six decimal places when rounding fractional results.
