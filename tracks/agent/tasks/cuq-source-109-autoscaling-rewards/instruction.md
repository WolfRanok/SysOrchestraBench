# Review Gwydion's reward branches

The observation tracks consecutive no-op actions. Compare the cost-aware and latency-aware rewards at the frozen replica and delay probes. The replica reward is +1 at the desired count; otherwise it is 0 up to two consecutive no-ops and minus the count beyond two. The delay reward is minus the measured delay up to the limit; above it, the reward is minus the limit up to two no-ops and minus the product of the limit and count beyond two.

Read `/app/scenario.json`. Assess all four entries under `proposals` using the frozen model under `facts`. Select every proposal supported by the model and treat the proposals independently.

Write UTF-8 JSON to `/app/output/answer.json`. Submit an object with exactly one key, `selected`, containing an array of the selected proposal IDs. Use each ID at most once. Order is immaterial.
