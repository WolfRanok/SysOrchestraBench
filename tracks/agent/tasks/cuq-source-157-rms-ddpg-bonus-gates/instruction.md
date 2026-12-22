# Review delay reward branches

A valid intermediate placement earns a small reward. The terminal delay bonus is conditional: match or beat the global record, or strictly improve on the last episode without matching the record. Otherwise terminal reward is zero.

Read `/app/scenario.json`. Assess each proposal independently against the given `facts` and select every supported proposal.

Write UTF-8 JSON to `/app/output/answer.json` containing exactly one key, `selected`, with an array of unique proposal IDs. Order is immaterial.
