# Audit fog and edge replica headroom

Read `/app/scenario.json` for the fixed inputs and the candidate strategies.

Compare the two fixed single-cluster placements. A placement is feasible if it deploys the required replica count and the selected cluster has enough free CPU and RAM. Deployment cost is the selected cluster's fixed cost. Remaining CPU is the selected cluster's starting CPU capacity minus the deployed replicas' combined CPU reservation.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"fog"` and `"edge"` to metric objects. Include `feasible` (JSON boolean), `deployment_cost` (number), `remaining_cpu` (number).
- `preferred` maps each ranked metric to a JSON array of its best candidate IDs, in alphabetical order for ties. Rank `deployment_cost` (lower is better), `remaining_cpu` (higher is better). Compare the metrics independently.

Compare at full precision. For reported fractional results keep at least six decimal places when rounding is needed.
