# Review cloud service multiplexing

Two call graphs both invoke service Cache, and their requests can use its shared containers. The model tracks queuing, processing and communication.

Read `/app/scenario.json`. Use its frozen `facts` to assess each entry under `proposals` independently and select every supported proposal.

Write UTF-8 JSON to `/app/output/answer.json` containing exactly one key, `selected`, with an array of unique proposal IDs. Order is immaterial.
