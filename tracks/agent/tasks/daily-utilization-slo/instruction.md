# Daily utilization slo

Read `/app/scenario.json` for the fixed inputs and candidate strategies.

Use ceiling(arrival / (rate times utilization target)) for each phase. The static option keeps the peak allocation throughout. Charge by server-hours, report the time-weighted mean utilization, and whether both phases are at or below the target.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"static"` and `"adaptive"` to metric objects. Include `daily_cost` (number), `mean_utilization` (number), `complies` (boolean).
- `preferred` maps each ranked metric to an array of its best candidate IDs. Include all ties in alphabetical order. Rank `daily_cost` (smaller is better), `mean_utilization` (greater is better), `complies` (true first). Exclude null values and use an empty array if no candidate remains.

Compare at full precision. Retain at least six decimal places when rounding fractional results.
