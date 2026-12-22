# Review capacity-constrained main-path embedding

OMDD-MPE starts from a feasible deployment under storage, compute and link constraints. OMDD-ISA explores feasible swaps under simulated annealing. Compare a valid new candidate with higher makespan.

Read `/app/scenario.json`. Use its frozen `facts` to assess each entry under `proposals` independently and select every supported proposal.

Write UTF-8 JSON to `/app/output/answer.json` containing exactly one key, `selected`, with an array of unique proposal IDs. Order is immaterial.
