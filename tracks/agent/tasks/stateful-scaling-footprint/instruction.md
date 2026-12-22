# Stateful scaling footprint

Read `/app/scenario.json` for the fixed inputs and candidate strategies.

Compute current monthly cost. Report the worst fraction of VM capacity lost with one VM failure, assuming equal-capacity VMs within each strategy. Report whether the stated scaling procedure requires a maintenance window. Do not infer state preservation from the VM fraction.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"horizontal"` and `"vertical"` to metric objects. Include `monthly_usd` (number), `worst_vm_capacity_loss` (number), `maintenance_window_required` (boolean).
- `preferred` maps each ranked metric to an array of its best candidate IDs. Include all ties in alphabetical order. Rank `monthly_usd` (smaller is better), `worst_vm_capacity_loss` (smaller is better), `maintenance_window_required` (false first). Exclude null values and use an empty array if no candidate remains.

Compare at full precision. Retain at least six decimal places when rounding fractional results.
