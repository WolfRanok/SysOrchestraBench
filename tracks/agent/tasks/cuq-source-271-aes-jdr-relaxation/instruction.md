# Review AES-JDR model and approximation terms

The response model uses the reciprocal of residual processing capacity as the service-center delay. The solver relaxes integer replica counts, rounds them, then adjusts the routing probabilities. The approximation analysis compares against the relaxed optimum.

Read `/app/scenario.json`. Assess all four entries under `proposals` using the frozen model under `facts`. Select every proposal supported by the model and treat the proposals independently.

Write UTF-8 JSON to `/app/output/answer.json`. Submit an object with exactly one key, `selected`, containing an array of the selected proposal IDs. Use each ID at most once. Order is immaterial.
