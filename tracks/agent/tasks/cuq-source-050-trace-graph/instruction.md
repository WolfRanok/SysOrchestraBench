# Build a runtime profiling specification

A RESCAPE profiling job builds a directed graph over the application's microservices and a feature vector for each timestamp. The frozen profiling inputs contain observed caller-to-callee links and monitored CPU and GPU utilization. The deployment diagram also includes infrastructure helpers outside the modeled service inventory.

Read `/app/scenario.json`. Its `facts` specify the frozen model for this review. Inspect all four entries under `proposals` and select every proposal supported by the model. Evaluate the proposals independently.

Write a UTF-8 JSON object to `/app/output/answer.json` with exactly one key, `selected`. Its value is an array of the chosen proposal IDs. Use the IDs as written. Order is immaterial and duplicates are invalid.
