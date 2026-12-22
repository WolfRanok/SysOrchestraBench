# Compare pooled and split authentication queues

Read `/app/scenario.json` for the fixed inputs and candidate strategies.

Traffic is routed to independent queues proportionally to their container counts. For a queue with c containers, rate mu per container, and arrival lambda, let a=lambda/mu and rho=a/c. Erlang C is tail / (prefix + tail) where prefix sums a^k/k! for k=0 through c-1, and tail is (a^c/c!) divided by 1-rho. Mean response time is 1/mu plus Erlang C divided by c*mu-lambda. Report the traffic-weighted mean in milliseconds and the worst fraction of installed service capacity lost on one active server failure.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"pooled"` and `"split"` to objects with fields `mean_response_ms` (number), `worst_capacity_loss_fraction` (number).
- `preferred` maps each ranked metric to a JSON array of all best candidate IDs, in alphabetical order for ties. Rank `mean_response_ms` (lower is better), `worst_capacity_loss_fraction` (lower is better). Compare each metric independently.

Compare at full precision. For fractional results keep at least six decimal places when rounding is needed.
