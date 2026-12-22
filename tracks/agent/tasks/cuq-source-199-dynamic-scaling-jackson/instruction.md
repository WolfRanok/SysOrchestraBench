# Review a heuristic and RSPPO pipeline

The multi-edge planner uses dynamic demand to decide replica counts, then learns placement and routing in an open Jackson model.

Read `/app/scenario.json`. Use its frozen `facts` to assess each entry under `proposals` independently and select every supported proposal.

Write UTF-8 JSON to `/app/output/answer.json` containing exactly one key, `selected`, with an array of unique proposal IDs. Order is immaterial.
