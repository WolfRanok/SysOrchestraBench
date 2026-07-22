# edge-ms-delay-sla

Build-style Terminal-Bench task: place microservice instances on a small edge
cluster so total delay meets `sla_delay` in the frozen scenario.

## Layout

- `environment/` — agent workspace (`scenario.json`, `mec_core.py`, `evaluate.py`)
- `solution/` — Oracle local-search solver
- `tests/` — separate verifier (golden scenario + mec_core copy)

## Regenerate scenario / SLA

From repo root:

```bash
python tracks/agent/scripts/gen_edge_ms_scenario.py
```

Then copy `environment/{scenario.json,mec_core.py}` into `tests/`.
