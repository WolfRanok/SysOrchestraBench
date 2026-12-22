# Review two symmetric merge calculations

An SMD runner evaluates merging same-type instance groups (score Ys), or dependent services across processors (score Yd). Ys divides total queue-delay reduction by all instances on the processor. For Yd, multiply the delay sum by the smaller total processor instance count, then divide by the model's normalization factor. The delay sum is communication delay plus a same-type saving multiplied by an indicator that is 1 only when processor instance totals differ.

Read `/app/scenario.json`. Its `facts` specify the frozen model for this review. Inspect all four entries under `proposals` and select every proposal supported by the model. Evaluate the proposals independently.

Write a UTF-8 JSON object to `/app/output/answer.json` with exactly one key, `selected`. Its value is an array of the chosen proposal IDs. Use the IDs as written. Order is immaterial and duplicates are invalid.
