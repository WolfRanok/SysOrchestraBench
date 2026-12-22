# Dvfs coefficients

Read `/app/scenario.json`. For each server report a list in frequency order. Each row is [frequency, idle power, dynamic power coefficient, capacity slope]. Dynamic power is beta times utilization times frequency squared. Service rate is base rate times (1+(frequency-1)*utilization), so the capacity slope is the coefficient of utilization.

Write `/app/output/audit.json` as a JSON object with exactly the keys named in the task, or the candidate names in the scenario when returning one row per policy. Use JSON booleans and null for the indicated fields. Keep at least six decimal places when rounding.
