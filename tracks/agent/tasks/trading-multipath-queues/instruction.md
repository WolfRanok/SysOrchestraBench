# Trading multipath queues

Read `/app/scenario.json`. For each candidate return [total minimum stable cores across distinct stage-host pairs, probability-weighted response ms, peak utilization, cross-processor calls per second, meets latency cap]. Sum path traffic before sizing shared stage-host queues. Require integer cores with strictly positive margin. Use the given queue approximation: rho^(sqrt(2*(c+1))) / (rate*c*(1-rho)), plus 1/rate service time. Add hop latency to each path per host change.

Write `/app/output/audit.json` as a JSON object with exactly the keys named in the task, or the candidate names in the scenario when returning one row per policy. Use JSON booleans and null for the indicated fields. Keep at least six decimal places when rounding.
