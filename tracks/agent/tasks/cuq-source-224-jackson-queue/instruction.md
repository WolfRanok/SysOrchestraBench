# Review a shared service queue

An open Jackson model groups a service's containers on one host as an M/M/c service center with one waiting line. Requests reach the center via probabilistic routes. Use the standard steady-state M/M/c interpretation and compare average response time for a given service on its host.

Read `/app/scenario.json`. Its `facts` specify the frozen model for this review. Inspect all four entries under `proposals` and select every proposal supported by the model. Evaluate the proposals independently.

Write a UTF-8 JSON object to `/app/output/answer.json` with exactly one key, `selected`. Its value is an array of the chosen proposal IDs. Use the IDs as written. Order is immaterial and duplicates are invalid.
