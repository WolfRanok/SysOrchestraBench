# Edge video footprint

Read `/app/scenario.json`. For each deployment return [hourly server cost, peak CPU fraction, peak memory fraction, fits every host]. Count all instances and use CPU and RAM capacity separately. Do not estimate access delay or scalability after redesign.

Write `/app/output/audit.json` as a JSON object with exactly the keys named in the task, or the candidate names in the scenario when returning one row per policy. Use JSON booleans and null for the indicated fields. Keep at least six decimal places when rounding.
