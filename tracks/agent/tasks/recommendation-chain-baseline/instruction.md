# Recommendation chain baseline

Read `/app/scenario.json`. Report minimum positive stable core count per stage as `stage_cores`, aggregate `total_cores`, and `single_host_fraction` if this minimum reservation is put on one host. Also report `bottleneck_rate` and `bottleneck_headroom` in req/s for this minimum allocation.

Write `/app/output/audit.json` as a JSON object with exactly the keys named in the task, or the candidate names in the scenario when returning one row per policy. Use JSON booleans and null for the indicated fields. Keep at least six decimal places when rounding.
