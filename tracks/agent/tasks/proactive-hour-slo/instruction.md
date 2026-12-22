# Proactive hour slo

Read `/app/scenario.json`. For immediate proactive scaling use floor of relative traffic increase times initial replicas. Report `added`, `final`, `hourly_cost`, `response_ms`, and `outside_minutes` given the resulting allocation for all 60 minutes. The acceptable delay interval includes both endpoints.

Write `/app/output/audit.json` as a JSON object with exactly the keys named in the task, or the candidate names in the scenario when returning one row per policy. Use JSON booleans and null for the indicated fields. Keep at least six decimal places when rounding.
