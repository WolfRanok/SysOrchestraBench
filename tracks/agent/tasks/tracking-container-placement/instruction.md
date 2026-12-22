# Tracking container placement

Read `/app/scenario.json` for the fixed inputs and candidate strategies.

Count distinct servers used. The h1 group sends every request to h2, incurring the inter-server delay only if the hosts differ. Each stage placement in the scenario covers all its required containers.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"colocated"` and `"distributed"` to objects with these fields. Include `servers_used` (number), `communication_ms` (number).
- `preferred` maps each ranked metric to a JSON array of all best candidate IDs, in alphabetical order for ties. Rank `servers_used` (lower is better), `communication_ms` (lower is better). Compare each metric independently. Exclude null values from ranking and use an empty array if no candidate remains.

Compare at full precision. Report rounded fractional results with at least six decimal places.
