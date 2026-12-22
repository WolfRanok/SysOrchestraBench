# Review migration scoring and acceptance

JMCR consolidates service instances. Its candidate score normalizes the change in service response plus adjacent communication relative to request arrival rate. Candidate migrations must satisfy resource, link, and critical path checks.

Read `/app/scenario.json`. Assess each proposal independently against the given `facts` and select every supported proposal.

Write UTF-8 JSON to `/app/output/answer.json` containing exactly one key, `selected`, with an array of unique proposal IDs. Order is immaterial.
