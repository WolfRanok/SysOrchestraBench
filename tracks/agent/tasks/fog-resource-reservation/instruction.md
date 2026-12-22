# Fog resource reservation

Read `/app/scenario.json`. Each host row gives the number of service and database instances. Return [host reserved core counts, host reserved RAM in GB, CPU population variance, RAM population variance] for each placement. Keep the variances separate in their original units.

Write `/app/output/audit.json` as a JSON object with exactly the keys named in the task, or the candidate names in the scenario when returning one row per policy. Use JSON booleans and null for the indicated fields. Keep at least six decimal places when rounding.
