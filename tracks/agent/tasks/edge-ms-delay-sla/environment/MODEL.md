# Edge placement SLA (read-only)

Frozen stage-1 workload: `/app/scenario.json`.

1. Write `/app/output/deployment.json` and run:
   `python3 /app/evaluate.py /app/output/deployment.json`
2. When stage-1 SLA passes, a second workload unlocks to
   `/app/scenario_stage2.json`.
3. Write `/app/output/deployment_stage2.json` and run:
   `python3 /app/evaluate.py --stage 2 /app/output/deployment_stage2.json`

Both stages must meet their `sla_delay` and `sla_load`.
