# Multi container communication

Read `/app/scenario.json` for the fixed inputs and candidate strategies.

Expand each listed service interaction across all of its container pairs, dividing its weight equally. Count each expanded pair once in the half-weighted distance sum. Same-host distance is zero. Compute population CPU utilization variance and minimum absolute CPU headroom across the three nodes as a scalability proxy.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"local"` and `"spread"` to metric objects. Include `communication` (number), `variance` (number), `min_cpu_headroom` (number).
- `preferred` maps each ranked metric to an array of its best candidate IDs. Include all ties in alphabetical order. Rank `communication` (smaller is better), `variance` (smaller is better), `min_cpu_headroom` (greater is better). Exclude null values and use an empty array if no candidate remains.

Compare at full precision. Retain at least six decimal places when rounding fractional results.
