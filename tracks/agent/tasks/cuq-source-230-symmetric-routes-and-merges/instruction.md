# Review SMD operational choices

SMD handles delay-sensitive services in data centers. Symmetric eligible paths are identical in service capacity and other modeled path characteristics.

Read `/app/scenario.json`. Use its frozen `facts` to assess each entry under `proposals` independently and select every supported proposal.

Write UTF-8 JSON to `/app/output/answer.json` containing exactly one key, `selected`, with an array of unique proposal IDs. Order is immaterial.
