# Review a Karmada placement extension

A Global Topology Manager (GTM) augments an administrator-configured Karmada federation policy. Prometheus supplies network and resource observations for placement decisions.

Read `/app/scenario.json`. Assess all four entries under `proposals` using the frozen model under `facts`. Select every proposal supported by the model and treat the proposals independently.

Write UTF-8 JSON to `/app/output/answer.json`. Submit an object with exactly one key, `selected`, containing an array of the selected proposal IDs. Use each ID at most once. Order is immaterial.
