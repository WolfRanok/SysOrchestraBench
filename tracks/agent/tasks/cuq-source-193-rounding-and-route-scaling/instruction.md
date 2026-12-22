# Review approximation and post-rounding routing

AES-JDR relaxes deployment, rounds the placement, then scales routing probabilities from the fractional solution. Its bound includes propagation and processing ratios. Audit the complexity claims using the evidence available.

Read `/app/scenario.json`. Assess each proposal independently against the given `facts` and select every supported proposal.

Write UTF-8 JSON to `/app/output/answer.json` containing exactly one key, `selected`, with an array of unique proposal IDs. Order is immaterial.
