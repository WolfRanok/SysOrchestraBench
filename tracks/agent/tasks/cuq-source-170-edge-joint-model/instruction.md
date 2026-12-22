# Review edge service model assumptions

The model uses a weighted undirected edge-server network, Poisson requests and service DAGs. It studies service placement and routing with scarce edge resources.

Read `/app/scenario.json`. Assess all four entries under `proposals` using the frozen model under `facts`. Select every proposal supported by the model and treat the proposals independently.

Write UTF-8 JSON to `/app/output/answer.json`. Submit an object with exactly one key, `selected`, containing an array of the selected proposal IDs. Use each ID at most once. Order is immaterial.
