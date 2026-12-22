# Compare two edge server options

An e-commerce backend runs as a microservice chain on a single server. Its peak processing requirement is given in `/app/scenario.json`, along with two server options and an instruction count for one representative request. Each option runs the whole chain on one server. MIPS means million instructions per second.

The cost is the server's hourly rate. For the representative request, calculate execution time in milliseconds as 1000 times the request's million instructions divided by the server capacity in MIPS. This execution-time model includes time to execute the instructions.

Write `/app/output/audit.json` as a JSON object with exactly these keys:

- `candidates`: keys `X` and `Y`, each with numeric fields `hourly_cost_usd` and `execution_time_ms`.
- `lowest_cost_candidate`: the ID with the lower hourly cost.
- `fastest_candidate`: the ID with the shorter execution time.

Compare each metric independently using the supplied inputs.
