# Transcode storage makespan

Read `/app/scenario.json` for the fixed inputs and candidate strategies.

Sum sequential service times (work divided by host speed) and cross-host transfer times (payload divided by bandwidth). Same-host transfers contribute zero. Report premium server storage utilization with one slot per hosted stage.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"concentrated"` and `"distributed"` to objects with these fields. Include `makespan_s` (number), `premium_storage_utilization` (number).
- `preferred` maps each ranked metric to a JSON array of all best candidate IDs, in alphabetical order for ties. Rank `makespan_s` (lower is better), `premium_storage_utilization` (lower is better). Compare each metric independently. Exclude null values from ranking and use an empty array if no candidate remains.

Compare at full precision. Report rounded fractional results with at least six decimal places.
