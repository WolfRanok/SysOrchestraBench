# Review the interaction-aware placement comparison

The benchmark compares a layout concentrating strongly interacting services with a balanced layout. It reports service degradation under higher occupancy, without assigning a universal inverse-proportional law.

Read `/app/scenario.json`. Assess each proposal independently against the given `facts` and select every supported proposal.

Write UTF-8 JSON to `/app/output/answer.json` containing exactly one key, `selected`, with an array of unique proposal IDs. Order is immaterial.
