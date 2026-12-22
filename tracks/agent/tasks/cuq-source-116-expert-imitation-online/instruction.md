# Review behavior cloning and online correction

An expert estimates compute delay by sharing frequency with tasks assigned so far. A later placement on the same node adds contention. The two-phase pipeline clones expert demonstrations before online SAC fine-tuning.

Read `/app/scenario.json`. Assess each proposal independently against the given `facts` and select every supported proposal.

Write UTF-8 JSON to `/app/output/answer.json` containing exactly one key, `selected`, with an array of unique proposal IDs. Order is immaterial.
