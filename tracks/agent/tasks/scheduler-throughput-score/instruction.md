# Compare two microservice schedulers

An e-commerce platform is comparing a general scheduler and a topology-aware scheduler. Read `/app/scenario.json` for their hourly costs and the stress and moderate operating profiles. Each profile gives a load factor and an unadjusted latency factor. Both schedulers use the same base efficiency and profile load factor.

- The latency factor represents the fraction of efficiency retained. A scheduler retains `1 - (1 - latency_factor) * latency_loss_multiplier` after the latency effect.
- Effective throughput is base throughput times base efficiency, load factor, and the scheduler's adjusted latency factor.
- System Score is effective throughput divided by `throughput_score_divisor` minus the hourly cost divided by `cost_score_divisor`. Use the throughput under the profile being scored.

Write `/app/output/audit.json` as a JSON object with exactly these keys:

- `candidates`: keys `general` and `topology_aware`. Each has numeric `stress_throughput_rps` for the stress profile and numeric `moderate_system_score` for the moderate profile.
- `highest_stress_throughput_candidate`: the ID with higher stress throughput.
- `highest_moderate_score_candidate`: the ID with higher moderate System Score.

Compare at full calculation precision.
