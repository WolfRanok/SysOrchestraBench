# Review two autoscaling loops

Compare a fixed rule watching sustained CPU use with an online learner that receives state and reward feedback. The learner needs reward design and training; operations continue to monitor it after deployment.

Read `/app/scenario.json`. Assess each proposal independently against the given `facts` and select every supported proposal.

Write UTF-8 JSON to `/app/output/answer.json` containing exactly one key, `selected`, with an array of unique proposal IDs. Order is immaterial.
