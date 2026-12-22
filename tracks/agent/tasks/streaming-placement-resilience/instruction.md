# Streaming placement resilience

Read `/app/scenario.json`. For each placement report [mean chain response ms, maximum stages removed by one used host failure, complete chain survives every used host failure]. Use reciprocal capacity margin for each stage, and add a hop only across different hosts.

Write `/app/output/audit.json` as a JSON object with exactly the keys named in the task, or the candidate names in the scenario when returning one row per policy. Use JSON booleans and null for the indicated fields. Keep at least six decimal places when rounding.
