# Review MFDS scaling order and revenue

MFDS compares delay changes against operating costs and distinguishes scaling that fits on one host from distributed scaling. Use the frozen execution and traffic policy.

Read `/app/scenario.json`. Assess all four entries under `proposals` using the frozen model under `facts`. Select every proposal supported by the model and treat the proposals independently.

Write UTF-8 JSON to `/app/output/answer.json`. Submit an object with exactly one key, `selected`, containing an array of the selected proposal IDs. Use each ID at most once. Order is immaterial.
