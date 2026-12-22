# Review the HephaestusForge benchmark table

Lower rejection, cost and Gini are better on their own metrics. Compare the reported approaches within this evaluation.

Read `/app/scenario.json`. Use its frozen `facts` to assess each entry under `proposals` independently and select every supported proposal.

Write UTF-8 JSON to `/app/output/answer.json` containing exactly one key, `selected`, with an array of unique proposal IDs. Order is immaterial.
