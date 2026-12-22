# Review joint cloud placement and routing stages

GMDA allocates containers on processors. RMPR clusters and maps request flows. The model considers multiplexed services, container sharing and open Jackson response times.

Read `/app/scenario.json`. Use its frozen `facts` to assess each entry under `proposals` independently and select every supported proposal.

Write UTF-8 JSON to `/app/output/answer.json` containing exactly one key, `selected`, with an array of unique proposal IDs. Order is immaterial.
