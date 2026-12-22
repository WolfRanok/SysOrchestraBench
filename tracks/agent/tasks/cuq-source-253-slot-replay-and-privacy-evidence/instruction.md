# Review time-slot replay and waiting-time rewards

MB_DDPG uses slot-specific replay and a reward that compares waiting time with the preceding iteration initially, then with that slot's best. The state contains placement, current requests and the actual queue, with no separate prediction of future arrivals. The supplied evaluation did not measure privacy or centralized training overhead.

Read `/app/scenario.json`. Assess each proposal independently against the given `facts` and select every supported proposal.

Write UTF-8 JSON to `/app/output/answer.json` containing exactly one key, `selected`, with an array of unique proposal IDs. Order is immaterial.
