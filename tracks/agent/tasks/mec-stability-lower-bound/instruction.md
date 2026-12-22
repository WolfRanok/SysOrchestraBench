# Mec stability lower bound

Read `/app/scenario.json`. Compute the componentwise minimum positive integer stable core allocation `minimum_cores` in stage order. Report its `hourly_cost`, `m2_utilization`, and `processing_ms` under the given reciprocal margin model, excluding transmission. This is a stable baseline rather than a proposed placement.

Write `/app/output/audit.json` as a JSON object with exactly the keys named in the task, or the candidate names in the scenario when returning one row per policy. Use JSON booleans and null for the indicated fields. Keep at least six decimal places when rounding.
