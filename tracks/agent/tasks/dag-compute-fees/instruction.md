# Dag compute fees

Read `/app/scenario.json`. For each placement report [compute-only fork-join time in ms, deployment fee]. The first two stages are parallel and the third waits for both. Fee sums the three specified deployments.

Write `/app/output/audit.json` as a JSON object with exactly the keys named in the task, or the candidate names in the scenario when returning one row per policy. Use JSON booleans and null for the indicated fields. Keep at least six decimal places when rounding.
