# Review RMS DDPG reward boundaries

For a chain of n services, a successful intermediate placement earns 1/n. If all services are deployed and delay beats the previous episode without matching the global record, the terminal reward is 1 plus 0.1 times the improvement.

Read `/app/scenario.json`. Use its frozen `facts` to assess each entry under `proposals` independently and select every supported proposal.

Write UTF-8 JSON to `/app/output/answer.json` containing exactly one key, `selected`, with an array of unique proposal IDs. Order is immaterial.
