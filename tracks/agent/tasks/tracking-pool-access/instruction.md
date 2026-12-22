# Tracking pool access

Read `/app/scenario.json` for the fixed inputs and candidate strategies.

Use Erlang C. For offer a = arrival / per-core rate, prefix sums a^k/k! for 0 to c-1 and tail is a^c/(c! * (1-a/c)), where c is the stage core count. Wq is tail/(prefix+tail) divided by c times rate minus arrival. Split traffic by container count across hosting servers. Report average execution plus round-trip serialization and the fixed 15 ms propagation term once. Report costs and worst installed capacity lost if one used server fails.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"dense"` and `"split"` to metric objects. Include `mean_access_ms` (number), `hourly_cost` (number), `worst_capacity_lost` (number).
- `preferred` maps each ranked metric to an array of its best candidate IDs. Include all ties in alphabetical order. Rank `mean_access_ms` (smaller is better), `hourly_cost` (smaller is better), `worst_capacity_lost` (smaller is better). Exclude null values and use an empty array if no candidate remains.

Compare at full precision. Retain at least six decimal places when rounding fractional results.
