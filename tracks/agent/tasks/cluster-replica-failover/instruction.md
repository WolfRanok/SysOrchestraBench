# Audit cloud and edge replica deployments

Read `/app/scenario.json` for the fixed inputs and the candidate strategies.

Compare two fixed replica placements. A placement is feasible if it deploys the required replica count and no occupied cluster exceeds its CPU or RAM capacity. Deployment cost is charged once for each occupied cluster. For single-cluster fault tolerance, report the largest fraction of all replicas that could be lost if one occupied cluster fails. Fewer lost replicas is better.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"cloud"` and `"edge"` to metric objects. Include `feasible` (JSON boolean), `deployment_cost` (number), `worst_replica_loss_fraction` (number).
- `preferred` maps each ranked metric to a JSON array of its best candidate IDs, in alphabetical order for ties. Rank `deployment_cost` (lower is better), `worst_replica_loss_fraction` (lower is better). Compare the metrics independently.

Compare at full precision. For reported fractional results keep at least six decimal places when rounding is needed.
