# Review a mobile edge orchestration plan

Service chains run on finite-capacity edge hosts. Demand varies, and sending data between hosts can add delay. Review design choices for keeping service quality under changing demand.

Read `/app/scenario.json`. Assess each proposal independently against the given `facts` and select every supported proposal.

Write UTF-8 JSON to `/app/output/answer.json` containing exactly one key, `selected`, with an array of unique proposal IDs. Order is immaterial.
