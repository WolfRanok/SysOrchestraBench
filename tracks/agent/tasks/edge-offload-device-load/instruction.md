# Edge offload device load

Read `/app/scenario.json` for the fixed inputs and candidate strategies.

Divide work in megacycles by processor speed. Offloading adds input transmission time, with negligible return time. Report latency, transmitted input, and megacycles processed on the device as the local resource burden.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"local"` and `"offload"` to objects with these fields. Include `completion_s` (number), `network_mbit` (number), `device_megacycles` (number).
- `preferred` maps each ranked metric to a JSON array of all best candidate IDs, in alphabetical order for ties. Rank `completion_s` (lower is better), `network_mbit` (lower is better), `device_megacycles` (lower is better). Compare each metric independently. Exclude null values from ranking and use an empty array if no candidate remains.

Compare at full precision. Report rounded fractional results with at least six decimal places.
