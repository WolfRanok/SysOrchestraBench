# Autoscaler risk floors

Read `/app/scenario.json`. For each policy report [normal-state latency using CPU in percentage points, probability of failure, expected additive penalty component]. Treat these as three separate components; do not combine into a mean latency or infer instance cost.

Write `/app/output/audit.json` as a JSON object with exactly the keys named in the task, or the candidate names in the scenario when returning one row per policy. Use JSON booleans and null for the indicated fields. Keep at least six decimal places when rounding.
