# Modularity peak reservation

Read `/app/scenario.json`. For each policy report [modularity gain, peak reserved CPU cores]. A node hosts the indicated number of single-core stages. For the move use (inside+2*to_group)/(2m)-((total+degree)/(2m))^2 minus [inside/(2m)-(total/(2m))^2-(degree/(2m))^2]; no move gives zero gain.

Write `/app/output/audit.json` as a JSON object with exactly the keys named in the task, or the candidate names in the scenario when returning one row per policy. Use JSON booleans and null for the indicated fields. Keep at least six decimal places when rounding.
