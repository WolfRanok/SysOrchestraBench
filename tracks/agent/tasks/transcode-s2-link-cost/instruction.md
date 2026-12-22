# Transcode s2 link cost

Read `/app/scenario.json`. Compare only the S2 stage reached from an edge predecessor. Report `same_edge` and `remote_cloud` as [S2 latency ms including this incoming hop, S2 cloud spend per hour]. The local case has no network term. The remote case uses propagation and payload/bandwidth, and pays for S2 only.

Write `/app/output/audit.json` as a JSON object with exactly the keys named in the task, or the candidate names in the scenario when returning one row per policy. Use JSON booleans and null for the indicated fields. Keep at least six decimal places when rounding.
