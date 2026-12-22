# Compare vertical and horizontal encoder scaling

Read `/app/scenario.json` for the fixed inputs and candidate strategies.

For each service instance group use response time 1 divided by its capacity minus arrival rate. Encoder traffic shares are supplied. Report traffic-weighted encoder response time, and add decoder response time and expected cross-node hop time for end-to-end response. For fault isolation, report the fraction of encoder capacity remaining after the worst single encoder-host failure; also report whether the chain can withstand failure of its decoder host. The fraction compares surviving capacity, not guaranteed throughput.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"vertical"` and `"horizontal"` to objects with fields `encoder_response_ms` (number), `end_to_end_ms` (number), `worst_encoder_capacity_survives` (number), `decoder_failure_chain_survives` (JSON boolean).
- `preferred` maps each ranked metric to a JSON array of all best candidate IDs, in alphabetical order for ties. Rank `encoder_response_ms` (lower is better), `end_to_end_ms` (lower is better), `worst_encoder_capacity_survives` (higher is better). Compare each metric independently.

Compare at full precision. For fractional results keep at least six decimal places when rounding is needed.
