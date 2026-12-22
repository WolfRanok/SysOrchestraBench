# Compare local filtering with edge offloading

Read `/app/scenario.json` for the fixed inputs and candidate strategies.

Compute processing duration from cycles and CPU frequency. Offloading adds the uplink duration, payload divided by bandwidth. For local UE energy, evaluate coefficient times UE frequency in Hz times cycles. For offloaded UE energy, charge radio power times uplink duration. Report time in milliseconds and energy in joules.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"local"` and `"edge"` to objects with fields `latency_ms` (number), `device_energy_j` (number).
- `preferred` maps each ranked metric to a JSON array of all best candidate IDs, in alphabetical order for ties. Rank `latency_ms` (lower is better), `device_energy_j` (lower is better). Compare each metric independently.

Compare at full precision. For fractional results keep at least six decimal places when rounding is needed.
