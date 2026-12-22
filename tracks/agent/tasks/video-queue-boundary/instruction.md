# Video queue boundary

Read `/app/scenario.json`. For each placement report [first rate, second rate, stable, sum of service response times in ms]. Service rate is node capacity divided by stage intensity. Stability requires strictly positive margin at each stage; otherwise response is null. This is the service component only.

Write `/app/output/audit.json` as a JSON object with exactly the keys named in the task, or the candidate names in the scenario when returning one row per policy. Use JSON booleans and null for the indicated fields. Keep at least six decimal places when rounding.
