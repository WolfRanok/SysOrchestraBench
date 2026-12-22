# Review a digital-twin comparison

The CEC trial compares DTDRLMO with local execution, a greedy baseline and a DRL baseline without the digital twin. Assess the study's architectural explanation of its observed performance.

Read `/app/scenario.json`. Use its frozen `facts` to assess each entry under `proposals` independently and select every supported proposal.

Write UTF-8 JSON to `/app/output/answer.json` containing exactly one key, `selected`, with an array of unique proposal IDs. Order is immaterial.
