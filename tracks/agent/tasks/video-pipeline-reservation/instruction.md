# Video pipeline reservation

Read `/app/scenario.json` for the fixed inputs and candidate strategies.

Sum work divided by host speed and cross-host payload divided by bandwidth. The input starts at LD. For fixed deployment resource usage, sum the reservations of all stages on each edge host and divide by edge capacity. Mark overload if the maximum exceeds one. Report traffic on E1–E2 in Mbit.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"central"` and `"pipeline"` to metric objects. Include `completion_s` (number), `peak_edge_utilization` (number), `congested_link_mbit` (number), `fits_edge_capacity` (boolean).
- `preferred` maps each ranked metric to an array of its best candidate IDs. Include all ties in alphabetical order. Rank `completion_s` (smaller is better), `peak_edge_utilization` (smaller is better), `congested_link_mbit` (smaller is better), `fits_edge_capacity` (true first). Exclude null values and use an empty array if no candidate remains.

Compare at full precision. Retain at least six decimal places when rounding fractional results.
