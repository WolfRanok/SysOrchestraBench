# Review HELAS queue and fitness rules

The HELAS fitness is the reciprocal of weighted total graph delay. The M/M/c model separates service time, waiting time and transfer time; weighted route contributions are positive.

Read `/app/scenario.json`. Assess all four entries under `proposals` using the frozen model under `facts`. Select every proposal supported by the model and treat the proposals independently.

Write UTF-8 JSON to `/app/output/answer.json`. Submit an object with exactly one key, `selected`, containing an array of the selected proposal IDs. Use each ID at most once. Order is immaterial.
