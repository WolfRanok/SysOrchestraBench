# Migration intermediate capacity

Read `/app/scenario.json`. Apply only explicitly specified moves simultaneously, before any unspecified follow-up consolidation. For each policy report [counts in H1,H2,L1,L2 order, active hosts, hourly resource charge, peak reserved fraction]. Hosts with remaining cores stay on.

Write `/app/output/audit.json` as a JSON object with exactly the keys named in the task, or the candidate names in the scenario when returning one row per policy. Use JSON booleans and null for the indicated fields. Keep at least six decimal places when rounding.
