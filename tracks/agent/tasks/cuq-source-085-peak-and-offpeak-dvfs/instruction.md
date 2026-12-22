# Review peak placement and off-peak control

DA-RSPPO optimizes a peak-demand plan. EA-DFS consumes that plan during off-peak operation, with the peak latency as a bound on off-peak delay.

Read `/app/scenario.json`. Use its frozen `facts` to assess each entry under `proposals` independently and select every supported proposal.

Write UTF-8 JSON to `/app/output/answer.json` containing exactly one key, `selected`, with an array of unique proposal IDs. Order is immaterial.
