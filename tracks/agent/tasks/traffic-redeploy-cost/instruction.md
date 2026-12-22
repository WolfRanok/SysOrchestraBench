# Traffic redeploy cost

Read `/app/scenario.json`. For each policy return [morning aggregate inter-service transmission ms, afternoon aggregate inter-service transmission ms, total USD]. Charge the deployment change only between periods. Count only specified service-to-service payloads, excluding device ingress.

Write `/app/output/audit.json` as a JSON object with exactly the keys named in the task, or the candidate names in the scenario when returning one row per policy. Use JSON booleans and null for the indicated fields. Keep at least six decimal places when rounding.
