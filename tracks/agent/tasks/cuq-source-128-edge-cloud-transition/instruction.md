# Review a function-transition latency specification

A transition latency starts when the preceding function finishes and ends when its successor finishes. Each function can run on the edge or in the cloud. The model multiplies the corresponding placement probabilities to weight the four possible ordered transitions. Cloud-to-cloud transmission is assumed free. For cloud-to-edge, transmission times depend on which destination edge server is selected.

Read `/app/scenario.json`. Its `facts` specify the frozen model for this review. Inspect all four entries under `proposals` and select every proposal supported by the model. Evaluate the proposals independently.

Write a UTF-8 JSON object to `/app/output/answer.json` with exactly one key, `selected`. Its value is an array of the chosen proposal IDs. Use the IDs as written. Order is immaterial and duplicates are invalid.
