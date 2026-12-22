# Aggregation capacity bound

Read `/app/scenario.json`. Return `capacity_rps`, `shortfall_rps`, `stable`, `service_time_ms`, and `processing_alone_meets_cap` for the source's two-instance deployment. The service-time floor is reciprocal per-instance rate. Nominal capacity is additive; a queue is stable only below capacity.

Write `/app/output/audit.json` as a JSON object with exactly the keys named in the task, or the candidate names in the scenario when returning one row per policy. Use JSON booleans and null for the indicated fields. Keep at least six decimal places when rounding.
