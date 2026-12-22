# Select a fog node using two distance rules

Read `/app/scenario.json` for the fixed inputs and candidate strategies.

Each link lists propagation in milliseconds and bandwidth in bytes per millisecond. For each policy report the three distance values in F1, F2, F3 order and all minimum-distance nodes, sorted alphabetically. Report actual latency of the selected links (the selected links have the same actual latency if tied) and their transmission times in selected-node order. Actual latency is propagation plus payload divided by bandwidth.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"propagation_only"` and `"full_latency"` to objects with fields `distance_ms` (JSON array of numbers), `selected_nodes` (JSON array of strings), `selected_transmission_ms` (JSON array of numbers), `actual_latency_ms` (number).
- `preferred` maps each ranked metric to a JSON array of all best candidate IDs, in alphabetical order for ties. Rank `actual_latency_ms` (lower is better). Compare each metric independently.

Compare at full precision. For fractional results keep at least six decimal places when rounding is needed.
