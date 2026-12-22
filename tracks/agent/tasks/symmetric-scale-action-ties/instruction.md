# Symmetric scale action ties

Read `/app/scenario.json`. All stages have the same starting allocation, traffic, service rate, unit cost and candidate-host probability. Evaluate the symmetry of the scalar revenue formula before making any routing-dependent prediction. Return `tied_top_actions`, `one_action_hourly`, `balanced_hourly`, `one_action_stage_counts` sorted ascending, and `balanced_stage_counts` sorted ascending.

Write `/app/output/audit.json` as a JSON object with exactly the keys named in the task, or the candidate names in the scenario when returning one row per policy. Use JSON booleans and null for the indicated fields. Keep at least six decimal places when rounding.
