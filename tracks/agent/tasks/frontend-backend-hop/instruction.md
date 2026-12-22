# Frontend backend hop

Read `/app/scenario.json` for the fixed inputs and candidate strategies.

Count communication between the two dependent stages and add the two processing durations for end-to-end response.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"colocated"` and `"distributed"` to objects with these fields. Include `communication_ms` (number), `response_ms` (number).
- `preferred` maps each ranked metric to a JSON array of all best candidate IDs, in alphabetical order for ties. Rank `communication_ms` (lower is better), `response_ms` (lower is better). Compare each metric independently. Exclude null values from ranking and use an empty array if no candidate remains.

Compare at full precision. Report rounded fractional results with at least six decimal places.
