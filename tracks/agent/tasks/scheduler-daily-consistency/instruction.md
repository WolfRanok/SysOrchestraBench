# Compare daily scheduler cost and consistency

Read `/app/scenario.json` for the fixed inputs and the candidate strategies.

Compare two microservice scheduler settings over the two operating phases. Use percentage-point values directly for utilization and efficiency. For each phase, efficiency is baseline efficiency minus the loss per request/second times the load increase above the baseline rate. Score is the utilization weight times utilization minus the efficiency penalty divided by that phase's efficiency. Compute the hour-weighted mean score, the daily cost from the per-percentage-point hourly rate, and the score drop from low to high load as a fraction of the low-load score.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"aggressive"` and `"conservative"` to metric objects. Include `average_score` (number), `daily_cost_usd` (number), `score_drop_fraction` (number).
- `preferred` maps each ranked metric to a JSON array of its best candidate IDs, in alphabetical order for ties. Rank `average_score` (higher is better), `daily_cost_usd` (lower is better), `score_drop_fraction` (lower is better). Compare the metrics independently.

Compare at full precision. For reported fractional results keep at least six decimal places when rounding is needed.
