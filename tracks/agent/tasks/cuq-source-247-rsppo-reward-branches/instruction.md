# Review phase-specific RSPPO rewards

The first stage receives a penalty for user access latency. During the following steps the reward combines latency, load variance and energy. Only the last valid placement receives completion bias c2. For the first-hop probe, access latency increases with distance while other conditions are fixed.

Read `/app/scenario.json`. Use its frozen `facts` to assess each entry under `proposals` independently and select every supported proposal.

Write UTF-8 JSON to `/app/output/answer.json` containing exactly one key, `selected`, with an array of unique proposal IDs. Order is immaterial.
