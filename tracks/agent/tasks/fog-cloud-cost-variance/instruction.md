# Fog cloud cost variance

Read `/app/scenario.json` for the fixed inputs and candidate strategies.

Compute per-instance computation as MI divided by its host MIPS times total host cores (the denominator is the product). Sum transfer times for the four listed flows, including local flows at local bandwidth. Compute population variance of occupied core fractions across all three nodes and the supplied weighted sum of communication, computation, and variance.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"cloud"` and `"hybrid"` to metric objects. Include `communication_s` (number), `computation_s` (number), `occupancy_variance` (number), `objective` (number).
- `preferred` maps each ranked metric to an array of its best candidate IDs. Include all ties in alphabetical order. Rank `communication_s` (smaller is better), `computation_s` (smaller is better), `occupancy_variance` (smaller is better), `objective` (smaller is better). Exclude null values and use an empty array if no candidate remains.

Compare at full precision. Retain at least six decimal places when rounding fractional results.
