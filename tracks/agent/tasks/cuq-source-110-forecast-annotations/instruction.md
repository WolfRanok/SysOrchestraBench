# Review a Kubernetes forecast integration

Gwydion deploys a per-service estimator alongside its reinforcement-learning controller. The evaluation compares access to estimated future demand with an agent lacking those estimates.

Read `/app/scenario.json`. Assess all four entries under `proposals` using the frozen model under `facts`. Select every proposal supported by the model and treat the proposals independently.

Write UTF-8 JSON to `/app/output/answer.json`. Submit an object with exactly one key, `selected`, containing an array of the selected proposal IDs. Use each ID at most once. Order is immaterial.
