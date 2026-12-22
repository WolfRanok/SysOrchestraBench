# Two path container provisioning

Read `/app/scenario.json` for the fixed inputs and candidate strategies.

For each service, sum the arrival rates of requests needing it. Multiply by each host's share to obtain host arrival rates. Provision the minimum number of containers such that utilization is at most the cap at each host with traffic. Use the supplied response model 1000 / (per-container service rate * (1 - utilization)) in milliseconds. Report the total hA containers, hC response on v2, and mean r2 critical-path response for hA then hC. Treat the two stage routing choices as independent. Add the inter-host delay only when the two draws select different hosts. Shares are ordered v1 then v2.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"consolidated"` and `"distributed"` to objects with these fields. Include `hA_containers` (number), `hC_v2_response_ms` (number), `r2_response_ms` (number).
- `preferred` maps each ranked metric to a JSON array of all best candidate IDs, in alphabetical order for ties. Rank `hA_containers` (lower is better), `hC_v2_response_ms` (lower is better), `r2_response_ms` (lower is better). Compare each metric independently. Exclude null values from ranking and use an empty array if no candidate remains.

Compare at full precision. Report rounded fractional results with at least six decimal places.
