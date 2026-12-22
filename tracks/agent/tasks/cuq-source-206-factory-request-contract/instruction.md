# Review a smart-factory service request contract

Factory requests carry an ordered service list, an arrival rate, a delay limit and a bandwidth requirement. Hosts have finite integer cores, and adjacent links have transmission and propagation latency.

Read `/app/scenario.json`. Assess all four entries under `proposals` using the frozen model under `facts`. Select every proposal supported by the model and treat the proposals independently.

Write UTF-8 JSON to `/app/output/answer.json`. Submit an object with exactly one key, `selected`, containing an array of the selected proposal IDs. Use each ID at most once. Order is immaterial.
