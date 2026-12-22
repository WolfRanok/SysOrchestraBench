# Profiling unit cost

Read `/app/scenario.json`. Report the USD costs under keys `profiling`, `training`, and `one_cycle` for one profiling event, one training event, and one of each. Also report `training_equivalents`, the number of training events with the same compute cost as one profile.

Write `/app/output/audit.json` as a JSON object with exactly the keys named in the task, or the candidate names in the scenario when returning one row per policy. Use JSON booleans and null for the indicated fields. Keep at least six decimal places when rounding.
