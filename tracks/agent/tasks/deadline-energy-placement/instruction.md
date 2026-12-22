# Deadline energy placement

Read `/app/scenario.json` for the fixed inputs and candidate strategies.

Use symmetric outbound and return links. Hop time is propagation plus payload divided by bandwidth. Add computing time and both hop times. Energy is link power times both hop durations plus compute duration times dynamic power, including idle power if the host was idle. For each deadline report energy if the candidate meets that deadline (inclusive), otherwise null. Rank non-null candidates by lower energy.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"v1"` and `"v2"` to objects with these fields. Include `latency_ms` (number), `energy_mj` (number), `tight_feasible_energy_mj` (number or null), `relaxed_feasible_energy_mj` (number).
- `preferred` maps each ranked metric to a JSON array of all best candidate IDs, in alphabetical order for ties. Rank `tight_feasible_energy_mj` (lower is better), `relaxed_feasible_energy_mj` (lower is better). Compare each metric independently. Exclude null values from ranking and use an empty array if no candidate remains.

Compare at full precision. Report rounded fractional results with at least six decimal places.
