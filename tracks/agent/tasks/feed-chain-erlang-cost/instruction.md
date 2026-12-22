# Compare feed chain deployment cost and latency

Read `/app/scenario.json` for the fixed inputs and candidate strategies.

Each stage is a stable M/M/c queue with c equal to its allocated cores and mu equal to its per-core service rate. Let a=lambda/mu. The Erlang C probability is tail / (prefix + tail), with prefix equal to the sum of a^k/k! for k=0 through c-1 and tail equal to (a^c/c!) divided by 1-a/c. Add 1/mu and Erlang C divided by c*mu-lambda for each stage, then convert to milliseconds and add the inter-processor hop delays. Charge for allocated cores and active processors. Report S3 utilization as a fraction.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"distributed"` and `"colocated"` to objects with fields `end_to_end_ms` (number), `deployment_cost` (number), `s3_utilization` (number).
- `preferred` maps each ranked metric to a JSON array of all best candidate IDs, in alphabetical order for ties. Rank `end_to_end_ms` (lower is better), `deployment_cost` (lower is better), `s3_utilization` (lower is better). Compare each metric independently.

Compare at full precision. For fractional results keep at least six decimal places when rounding is needed.
