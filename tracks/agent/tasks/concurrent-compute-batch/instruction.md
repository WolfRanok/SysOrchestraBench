# Compare shared and dedicated batch compute

Read `/app/scenario.json` for the fixed inputs and candidate strategies.

All four tasks arrive together. At each occupied node a task takes gigacycles per job times the number of concurrent tasks there divided by node frequency. Compute task-weighted mean completion time and batch makespan.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"colocated"` and `"distributed"` to objects with fields `mean_completion_s` (number), `makespan_s` (number).
- `preferred` maps each ranked metric to a JSON array of all best candidate IDs, in alphabetical order for ties. Rank `mean_completion_s` (lower is better), `makespan_s` (lower is better). Compare each metric independently.

Compare at full precision. For fractional results keep at least six decimal places when rounding is needed.
