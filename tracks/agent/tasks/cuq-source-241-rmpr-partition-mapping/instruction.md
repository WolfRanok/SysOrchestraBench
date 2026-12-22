# Review RMPR partitioning and mapping

RMPR uses tuple merges as a number-partitioning heuristic on three processors. The routing stage attempts to fit a partition on one processor first. For a partition of arrival rate 14 and per-core rate 5, use the ceiling of arrival rate divided by rate. Available cores are two on the first candidate and one on each of the other two candidates.

Read `/app/scenario.json`. Use its frozen `facts` to assess each entry under `proposals` independently and select every supported proposal.

Write UTF-8 JSON to `/app/output/answer.json` containing exactly one key, `selected`, with an array of unique proposal IDs. Order is immaterial.
