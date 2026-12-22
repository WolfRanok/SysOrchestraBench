# Fog feedback memory

Read `/app/scenario.json`. For each placement give [network feedback latency ms, peak reserved RAM GB]. Sum the two stage transfers and one database round-trip per stage. A local handoff contributes zero. Use the supplied Mbit and Mbps. Report reservation, since no node RAM capacities are specified.

Write `/app/output/audit.json` as a JSON object with exactly the keys named in the task, or the candidate names in the scenario when returning one row per policy. Use JSON booleans and null for the indicated fields. Keep at least six decimal places when rounding.
