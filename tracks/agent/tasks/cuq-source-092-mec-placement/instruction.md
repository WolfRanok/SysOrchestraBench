# Review MEC data-model checks

An edge placement model has a propagation matrix and a finite number of CPU cores per node. Requests arrive according to a Poisson process and follow predeclared service sequences. The matrix records zero for transfers staying on their host. A replica takes one core and replica counts are integral.

Read `/app/scenario.json`. Its `facts` specify the frozen model for this review. Inspect all four entries under `proposals` and select every proposal supported by the model. Evaluate the proposals independently.

Write a UTF-8 JSON object to `/app/output/answer.json` with exactly one key, `selected`. Its value is an array of the chosen proposal IDs. Use the IDs as written. Order is immaterial and duplicates are invalid.
