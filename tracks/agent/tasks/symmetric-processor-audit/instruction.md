# Symmetric processor audit

Read `/app/scenario.json`. For each scheme report [active processors, installed cores, stable on every path, inter-processor delay ms, maximum path utilization]. Use the supplied rate for known, unfused stages. For the merged path report null for overall stability and maximum utilization since the fused group rate is unspecified. For the separate path stability requires utilization below one. Do not estimate finite end-to-end response for the merged workload whose per-worker processing requirements are unspecified.

Write `/app/output/audit.json` as a JSON object with exactly the keys named in the task, or the candidate names in the scenario when returning one row per policy. Use JSON booleans and null for the indicated fields. Keep at least six decimal places when rounding.
