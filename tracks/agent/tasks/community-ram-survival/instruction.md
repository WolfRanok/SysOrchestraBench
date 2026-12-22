# Compare latency, edge RAM, and stage survival

Read `/app/scenario.json` for the fixed inputs and candidate strategies.

The three-stage chain runs in the listed communities. Use the supplied internal link parameters for same-community hops. Every hop contributes propagation plus payload divided by bandwidth. Add each stage's instruction count divided by its community's speed. Report RAM allocated in C1 across all application instances. For failure of C1, report the fraction of stages still hosted in a surviving community and whether the full chain, including ingress, survives.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"processing_first"` and `"distributed"` to objects with fields `chain_latency_ms` (number), `ram_c1_mb` (number), `surviving_stage_fraction` (number), `full_chain_survives` (JSON boolean).
- `preferred` maps each ranked metric to a JSON array of all best candidate IDs, in alphabetical order for ties. Rank `chain_latency_ms` (lower is better), `ram_c1_mb` (lower is better), `surviving_stage_fraction` (higher is better). Compare each metric independently.

Compare at full precision. For fractional results keep at least six decimal places when rounding is needed.
