# Review a reactive scaling policy

The MFDS-FPR controller runs on a mobile edge network. Its score is the sum of the running costs of the deployed instances. Delay is an admissibility band for the measured mean, and the preceding interval's observed arrival rate is available to the controller.

Read `/app/scenario.json`. Its `facts` specify the frozen model for this review. Inspect all four entries under `proposals` and select every proposal supported by the model. Evaluate the proposals independently.

Write a UTF-8 JSON object to `/app/output/answer.json` with exactly one key, `selected`. Its value is an array of the chosen proposal IDs. Use the IDs as written. Order is immaterial and duplicates are invalid.
