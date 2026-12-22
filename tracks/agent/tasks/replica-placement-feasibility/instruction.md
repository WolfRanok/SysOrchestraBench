# Replica placement feasibility

Read `/app/scenario.json`. Compare `greedy` (fill by descending available CPU, respecting both reserves) and `fixed` (the given hypothetical assignment). For each return [placement counts in C1–C4 order, feasibility, mean cost, mean latency, Gini, reward]. Report reward even for the hypothetical fixed assignment and make its feasibility explicit. Normalize latency and cost by the supplied denominators. Use the mean absolute pairwise replica difference divided by twice the mean replica count for Gini.

Write `/app/output/audit.json` as a JSON object with exactly the keys named in the task, or the candidate names in the scenario when returning one row per policy. Use JSON booleans and null for the indicated fields. Keep at least six decimal places when rounding.
