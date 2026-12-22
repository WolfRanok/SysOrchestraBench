# Review constrained dynamic scale-out

The operator wants to add more replicas than fit on the best server. The algorithm compares partial additions with migrating an independent service. Scale-out revenue weights delay reduction per added core and operating cost by route share.

Read `/app/scenario.json`. Use its frozen `facts` to assess each entry under `proposals` independently and select every supported proposal.

Write UTF-8 JSON to `/app/output/answer.json` containing exactly one key, `selected`, with an array of unique proposal IDs. Order is immaterial.
