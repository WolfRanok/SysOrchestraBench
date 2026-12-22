# Review episode-level reward sharing

The RSDQL implementation copies the terminal reward to earlier actions. The reference baseline for the comparison pays immediate costs. A valid episode finds a new best normalized joint cost.

Read `/app/scenario.json`. Assess each proposal independently against the given `facts` and select every supported proposal.

Write UTF-8 JSON to `/app/output/answer.json` containing exactly one key, `selected`, with an array of unique proposal IDs. Order is immaterial.
