# Bookinfo network overhead

Read `/app/scenario.json` for the fixed inputs and candidate strategies.

Use the given distinct-node distance and zero same-node distance. Multiply the sum of interaction weight times distance by one half, counting each listed interaction once.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"partial"` and `"full"` to objects with these fields. Include `overhead` (number).
- `preferred` maps each ranked metric to a JSON array of all best candidate IDs, in alphabetical order for ties. Rank `overhead` (lower is better). Compare each metric independently. Exclude null values from ranking and use an empty array if no candidate remains.

Compare at full precision. Report rounded fractional results with at least six decimal places.
