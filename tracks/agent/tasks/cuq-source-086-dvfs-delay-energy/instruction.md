# Review a DVFS performance model

Compare frequency changes while holding the path and utilization fixed. The model separates transmission, queueing and processing. Its processing energy is proportional to utilization times frequency squared.

Read `/app/scenario.json`. Use its frozen `facts` to assess each entry under `proposals` independently and select every supported proposal.

Write UTF-8 JSON to `/app/output/answer.json` containing exactly one key, `selected`, with an array of unique proposal IDs. Order is immaterial.
