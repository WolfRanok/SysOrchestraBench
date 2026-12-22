# Symmetric queue capacity

Read `/app/scenario.json` for the fixed inputs and candidate strategies.

Use Erlang C. For offer a = arrival / per-core rate, prefix sums a^k/k! for 0 to c-1 and tail is a^c/(c! * (1-a/c)), where c is the stage core count. Wq is tail/(prefix+tail) divided by c times rate minus arrival. Compute communication, first-stage queuing and complete response (service plus queue plus network). Report these nominal metrics as a counterfactual even for a deployment that over-reserves the processor. Check capacity by summing reserved cores by host. The other identical concentrated path has the same metrics.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"concentrated"` and `"dedicated"` to metric objects. Include `communication_ms` (number), `m1_queue_ms` (number), `nominal_response_ms` (number), `fits_processors` (boolean).
- `preferred` maps each ranked metric to an array of its best candidate IDs. Include all ties in alphabetical order. Rank `communication_ms` (smaller is better), `m1_queue_ms` (smaller is better), `nominal_response_ms` (smaller is better), `fits_processors` (true first). Exclude null values and use an empty array if no candidate remains.

Compare at full precision. Retain at least six decimal places when rounding fractional results.
