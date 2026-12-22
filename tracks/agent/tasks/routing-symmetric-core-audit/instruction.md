# Routing symmetric core audit

Read `/app/scenario.json`. For dedicated and split placement return [cores for S1, total cores for S2, cores for S3, end-to-end communication ms, S2 queuing delay ms]. Apply the explicit source sizing convention ceil(arrival/rate)+1 to total cores before splitting S2 equally. The two halves use separate hosts with equal rates and distances, so each gets half the traffic. All consecutive stage hosts are distinct. Use the supplied approximation: queuing seconds = rho/(rate*(1-rho)).

Write `/app/output/audit.json` as a JSON object with exactly the keys named in the task, or the candidate names in the scenario when returning one row per policy. Use JSON booleans and null for the indicated fields. Keep at least six decimal places when rounding.
