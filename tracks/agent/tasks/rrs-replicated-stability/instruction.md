# Rrs replicated stability

Read `/app/scenario.json` for the fixed inputs and candidate strategies.

Distribute incoming flow to each stage in proportion to allocated cores, independently of the prior host. Compute hourly cost using the fixed per-core rates. Compute response as weighted reciprocal service-rate margins plus expected network hop delay, or null if any stage is unstable. For single server loss, report the minimum remaining complete-chain capacity across either host failure, as a service-rate ceiling rather than a promise to absorb all load.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"specialized"` and `"replicated"` to metric objects. Include `hourly_cost` (number), `response_ms` (number or null), `worst_remaining_chain_rps` (number).
- `preferred` maps each ranked metric to an array of its best candidate IDs. Include all ties in alphabetical order. Rank `hourly_cost` (smaller is better), `response_ms` (smaller is better), `worst_remaining_chain_rps` (greater is better). Exclude null values and use an empty array if no candidate remains.

Compare at full precision. Retain at least six decimal places when rounding fractional results.
