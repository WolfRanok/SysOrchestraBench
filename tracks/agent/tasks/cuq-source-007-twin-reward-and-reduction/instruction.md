# Review DTDRLMO data flow

The state transition model predicts the next state from current state and action. Audit where the prediction is used and whether the supplied reduction documentation establishes both proposed simplifications.

Read `/app/scenario.json`. Assess each proposal independently against the given `facts` and select every supported proposal.

Write UTF-8 JSON to `/app/output/answer.json` containing exactly one key, `selected`, with an array of unique proposal IDs. Order is immaterial.
