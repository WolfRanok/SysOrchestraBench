# Symmetric resource isolation

Read `/app/scenario.json` for the fixed inputs and candidate strategies.

Use Erlang C. For offer a = arrival / per-core rate, prefix sums a^k/k! for 0 to c-1 and tail is a^c/(c! * (1-a/c)), where c is the stage core count. Wq is tail/(prefix+tail) divided by c times rate minus arrival. Add processing delay 1/rate at each stage and one hop if the stages use different processors. Report whether the stages are isolated on separate processors.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"merged"` and `"separated"` to metric objects. Include `response_ms` (number), `isolated` (boolean).
- `preferred` maps each ranked metric to an array of its best candidate IDs. Include all ties in alphabetical order. Rank `response_ms` (smaller is better), `isolated` (true first). Exclude null values and use an empty array if no candidate remains.

Compare at full precision. Retain at least six decimal places when rounding fractional results.
