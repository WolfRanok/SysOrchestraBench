# Two edge delay robustness

Read `/app/scenario.json` for the fixed inputs and candidate strategies.

Sum M/M/1 service responses and add network transmission time when the hosts differ. Convert megabytes to megabits using eight bits per byte. Report the lowest and highest instance utilizations. For the original robustness metric use the lowest utilization, preferring a smaller value.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"colocated"` and `"distributed"` to objects with these fields. Include `response_ms` (number), `min_utilization` (number), `max_utilization` (number).
- `preferred` maps each ranked metric to a JSON array of all best candidate IDs, in alphabetical order for ties. Rank `response_ms` (lower is better), `min_utilization` (lower is better). Compare each metric independently. Exclude null values from ranking and use an empty array if no candidate remains.

Compare at full precision. Report rounded fractional results with at least six decimal places.
