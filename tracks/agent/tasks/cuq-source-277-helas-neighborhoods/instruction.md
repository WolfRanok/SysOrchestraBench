# Review HELAS search neighborhoods

Each HELAS iteration creates offspring and then applies local search. Its neighborhoods vary total cores or swap instances across hosts while preserving each involved host's total cores.

Read `/app/scenario.json`. Assess all four entries under `proposals` using the frozen model under `facts`. Select every proposal supported by the model and treat the proposals independently.

Write UTF-8 JSON to `/app/output/answer.json`. Submit an object with exactly one key, `selected`, containing an array of the selected proposal IDs. Use each ID at most once. Order is immaterial.
