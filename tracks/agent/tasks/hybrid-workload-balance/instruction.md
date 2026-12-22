# Compare fog-first and hybrid transaction processing

Read `/app/scenario.json` for the fixed inputs and the candidate strategies.

A sequential process can remain on fog nodes or use the cloud. Total computation time sums each service's MI divided by its host's MIPS. Total communication time sums each flow size divided by the relevant bandwidth: local on the same machine, fog link between fog machines, and cloud link between fog and cloud. Compute CPU occupancy on each node as reserved cores divided by capacity, then take population variance across all three nodes, including unused nodes.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"fog"` and `"hybrid"` to metric objects. Include `computation_s` (number), `communication_s` (number), `cpu_occupancy_variance` (number).
- `preferred` maps each ranked metric to a JSON array of its best candidate IDs, in alphabetical order for ties. Rank `computation_s` (lower is better), `communication_s` (lower is better), `cpu_occupancy_variance` (lower is better). Compare the metrics independently.

Compare at full precision. For reported fractional results keep at least six decimal places when rounding is needed.
