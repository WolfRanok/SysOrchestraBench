# Review the RESCAPE recurrent cell

Trace the input to graph attention, the enhanced recurrent state, and the relationship between attention heads and the bidirectional recurrent stack.

Read `/app/scenario.json`. Assess all four entries under `proposals` using the frozen model under `facts`. Select every proposal supported by the model and treat the proposals independently.

Write UTF-8 JSON to `/app/output/answer.json`. Submit an object with exactly one key, `selected`, containing an array of the selected proposal IDs. Use each ID at most once. Order is immaterial.
