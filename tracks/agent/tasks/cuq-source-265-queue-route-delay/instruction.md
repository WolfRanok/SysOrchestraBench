# Review routed workload and path-delay rules

An open Jackson model represents a request path crossing hosted services. The observations include external arrivals at a downstream center and a probabilistic fraction of traffic from an upstream center. A service center runs one M/M/c queue. The latency accounting separates center response time from network transfer, and a same-host transfer has zero communication delay.

Read `/app/scenario.json`. Its `facts` specify the frozen model for this review. Inspect all four entries under `proposals` and select every proposal supported by the model. Evaluate the proposals independently.

Write a UTF-8 JSON object to `/app/output/answer.json` with exactly one key, `selected`. Its value is an array of the chosen proposal IDs. Use the IDs as written. Order is immaterial and duplicates are invalid.
