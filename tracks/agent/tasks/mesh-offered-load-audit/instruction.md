# Mesh offered load audit

Read `/app/scenario.json`. For the two-per-stage interpretation explicitly requested by the source, return [stage capacity req/s, stable, population variance of CPU reservation fractions].

Write `/app/output/audit.json` as a JSON object with exactly the keys named in the task, or the candidate names in the scenario when returning one row per policy. Use JSON booleans and null for the indicated fields. Keep at least six decimal places when rounding.
