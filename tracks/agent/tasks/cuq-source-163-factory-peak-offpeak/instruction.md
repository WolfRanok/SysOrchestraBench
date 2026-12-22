# Review peak and off-peak planning mechanics

In this factory study CDRA handles peak scheduling. Its CPA and NEA stages respectively provision cores and rank nodes; MA-OP migrates instances off peak to cut energy while protecting throughput.

Read `/app/scenario.json`. Assess all four entries under `proposals` using the frozen model under `facts`. Select every proposal supported by the model and treat the proposals independently.

Write UTF-8 JSON to `/app/output/answer.json`. Submit an object with exactly one key, `selected`, containing an array of the selected proposal IDs. Use each ID at most once. Order is immaterial.
