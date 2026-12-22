# Controller spike capacity

Read `/app/scenario.json`. Ignore controller dynamics and calculate the ideal throughput-capacity lower bound. `baseline_min` and `spike_min` are the minimum integer counts with capacity at least demand. Report `extra_needed`, `minimum_hour_cost` for exactly those counts in the two intervals, and `spike_zero_overshoot_count`.

Write `/app/output/audit.json` as a JSON object with exactly the keys named in the task, or the candidate names in the scenario when returning one row per policy. Use JSON booleans and null for the indicated fields. Keep at least six decimal places when rounding.
