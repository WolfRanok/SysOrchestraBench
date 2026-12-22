# Compare multi-metric and CPU-only cart scaling

Read `/app/scenario.json` for the fixed inputs and the candidate strategies.

The cart deployment compares two autoscaling policies. CPU is measured in millicores and memory in MiB. For each metric used, multiply current pod count by target utilization and per-pod request to get target total use. Desired pods for that metric equal the ceiling of current pods times observed use divided by target use. For the final pod count, take the ceiling of the weighted combination, with the candidate's supplied metric weights. Compute hourly deployment cost. For memory-pressure comparison, use the current memory usage divided by the post-scale aggregate memory request as a proxy, holding total memory use fixed. A lower ratio indicates more memory headroom.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"multi_metric"` and `"cpu_only"` to metric objects. Include `desired_pods` (number), `hourly_cost_usd` (number), `post_scale_memory_utilization` (number).
- `preferred` maps each ranked metric to a JSON array of its best candidate IDs, in alphabetical order for ties. Rank `desired_pods` (lower is better), `hourly_cost_usd` (lower is better), `post_scale_memory_utilization` (lower is better). Compare the metrics independently.

Compare at full precision. For reported fractional results keep at least six decimal places when rounding is needed.
