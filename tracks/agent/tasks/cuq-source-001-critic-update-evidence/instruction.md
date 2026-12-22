# Audit critic and advantage claims

BAMPP modifies the critic update relative to the PPO and A2C baselines. The available descriptions disagree on whether its state-value calculation is a difference or a quotient. The standard advantage can be checked independently.

Read `/app/scenario.json`. Assess each proposal independently against the given `facts` and select every supported proposal.

Write UTF-8 JSON to `/app/output/answer.json` containing exactly one key, `selected`, with an array of unique proposal IDs. Order is immaterial.
