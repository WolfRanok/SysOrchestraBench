# Review a deployment and routing evaluation

Compare the Random, Greedy, Assign Processors and AES-JDR approaches. Claims about effects of cores and demand apply to the reported evaluation setting.

Read `/app/scenario.json`. Assess each proposal independently against the given `facts` and select every supported proposal.

Write UTF-8 JSON to `/app/output/answer.json` containing exactly one key, `selected`, with an array of unique proposal IDs. Order is immaterial.
