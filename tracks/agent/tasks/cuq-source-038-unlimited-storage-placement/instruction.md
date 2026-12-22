# Review the OMDD-US placement proof

Storage is unlimited. The model sums compute times and dependent transfers without parallel compute benefits. The primary edge server has the maximum compute speed, and a split crosses a dependent edge with a positive payload over a finite bandwidth. OMDD-US ranks servers by compute speed.

Read `/app/scenario.json`. Assess all four entries under `proposals` using the frozen model under `facts`. Select every proposal supported by the model and treat the proposals independently.

Write UTF-8 JSON to `/app/output/answer.json`. Submit an object with exactly one key, `selected`, containing an array of the selected proposal IDs. Use each ID at most once. Order is immaterial.
