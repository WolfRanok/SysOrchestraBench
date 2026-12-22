# Review an autoscaler training design

The design under review penalizes repeated reversals, trains DQN for discrete actions with replay, and uses offline evaluation before deployment. It may use PPO for continuous allocation.

Read `/app/scenario.json`. Assess each proposal independently against the given `facts` and select every supported proposal.

Write UTF-8 JSON to `/app/output/answer.json` containing exactly one key, `selected`, with an array of unique proposal IDs. Order is immaterial.
