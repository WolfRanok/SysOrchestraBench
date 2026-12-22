# Bookinfo raw metrics

Read `/app/scenario.json`. For each candidate give [communication overhead, raw CPU population variance, raw RAM population variance]. Count each listed service pair once before applying factor 0.5. Include empty nodes. Do not combine variances or compute a normalized joint cost.

Write `/app/output/audit.json` as a JSON object with exactly the keys named in the task, or the candidate names in the scenario when returning one row per policy. Use JSON booleans and null for the indicated fields. Keep at least six decimal places when rounding.
