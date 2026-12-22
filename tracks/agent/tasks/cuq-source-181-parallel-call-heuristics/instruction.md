# Review the three-stage parallel-call planner

The planner targets utilization and cost under end-to-end deadlines. It considers a shared multi-server queue against independent queues with comparable stable load and total capacity.

Read `/app/scenario.json`. Use its frozen `facts` to assess each entry under `proposals` independently and select every supported proposal.

Write UTF-8 JSON to `/app/output/answer.json` containing exactly one key, `selected`, with an array of unique proposal IDs. Order is immaterial.
