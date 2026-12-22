# Compare two fork-join placements

Read `/app/scenario.json` for the fixed inputs and the candidate strategies.

A manufacturing analytics request follows the dependency graph given as incoming payloads for each service. Process services in topological order. A root starts at time zero. Each other service starts at the latest arrival among all its predecessors: predecessor completion time plus transfer time. Transfer time is zero for a co-located edge, or payload divided by link bandwidth for different hosts. Add work divided by the host's speed to get service completion. There is no resource-contention term in this model. Makespan is the completion of m5. Peak host work is the highest sum of computation work assigned to a single host.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"critical_path"` and `"balanced"` to metric objects. Include `makespan_s` (number), `peak_host_work_gflop` (number).
- `preferred` maps each ranked metric to a JSON array of its best candidate IDs, in alphabetical order for ties. Rank `makespan_s` (lower is better), `peak_host_work_gflop` (lower is better). Compare the metrics independently.

Compare at full precision. For reported fractional results keep at least six decimal places when rounding is needed.
