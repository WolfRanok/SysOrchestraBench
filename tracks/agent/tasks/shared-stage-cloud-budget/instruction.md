# Shared stage cloud budget

Read `/app/scenario.json`. Report `shared_arrival`, `min_replicas_at_capacity` for non-strict coverage, `cloud_usd_per_request`, and `max_integer_cloud_rps` under the budget if buying only S2 processing. Do not infer traffic splits.

Write `/app/output/audit.json` as a JSON object with exactly the keys named in the task, or the candidate names in the scenario when returning one row per policy. Use JSON booleans and null for the indicated fields. Keep at least six decimal places when rounding.
