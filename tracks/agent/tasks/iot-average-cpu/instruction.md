# Iot average cpu

Read `/app/scenario.json`. For each placement return [service time ms, arithmetic mean CPU utilization across both nodes, absolute utilization gap]. Use processing time 1/rate and include idle hosts in mean and gap.

Write `/app/output/audit.json` as a JSON object with exactly the keys named in the task, or the candidate names in the scenario when returning one row per policy. Use JSON booleans and null for the indicated fields. Keep at least six decimal places when rounding.
