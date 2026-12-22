# Gaming access service delay

Read `/app/scenario.json` for the fixed inputs and candidate strategies.

Split requests evenly across the two instances, compute service rate as compute capacity divided by intensity, and use the reciprocal service-rate margin as service delay. Access delay is supplied separately in milliseconds.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"near"` and `"fast"` to objects with these fields. Include `access_ms` (number), `service_ms` (number).
- `preferred` maps each ranked metric to a JSON array of all best candidate IDs, in alphabetical order for ties. Rank `access_ms` (lower is better), `service_ms` (lower is better). Compare each metric independently. Exclude null values from ranking and use an empty array if no candidate remains.

Compare at full precision. Report rounded fractional results with at least six decimal places.
