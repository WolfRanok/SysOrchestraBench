# Graph server capacity

Read `/app/scenario.json` for the fixed inputs and candidate strategies.

Use Erlang C. For offer a = arrival / per-core rate, prefix sums a^k/k! for 0 to c-1 and tail is a^c/(c! * (1-a/c)), where c is the stage core count. Wq is tail/(prefix+tail) divided by c times rate minus arrival. Each chain has separate instances and uses the smallest core count with stable service. Report requested active hosts and traffic-weighted communication delay. Enforce host capacity based on all placed instances. Only report traffic-weighted end-to-end response for capacity-feasible placements; use null otherwise.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"colocated"` and `"distributed"` to metric objects. Include `hosts_used` (number), `expected_communication_ms` (number), `capacity_feasible` (boolean), `response_ms` (number or null).
- `preferred` maps each ranked metric to an array of its best candidate IDs. Include all ties in alphabetical order. Rank `hosts_used` (smaller is better), `expected_communication_ms` (smaller is better), `capacity_feasible` (true first), `response_ms` (smaller is better). Exclude null values and use an empty array if no candidate remains.

Compare at full precision. Retain at least six decimal places when rounding fractional results.
