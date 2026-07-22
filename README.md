# SysOrchestraBench

**SysOrchestraBench** is a dual-track benchmark for **microservice orchestration** reasoning and agent problem-solving.

| Track | What it evaluates | Primary metrics |
|-------|-------------------|-----------------|
| **QA** | Closed / short / trade-off questions (CUQ / SAQ / TAQ) | Exact match (CUQ); LLM-as-Judge + Elo (SAQ / TAQ) |
| **Agent** | Executable Harbor / Terminal-Bench style tasks | Oracle reward; agent reward; interaction `effective_steps` |

Both tracks are first-class. QA captures conceptual and analytical skill from the microservice literature; Agent captures interactive repair / design / optimization under a verifier.

> Paper name and task taxonomy follow *SysOrchestraBench* (CUQ / SAQ / TAQ construction + evaluation). This repository is the open implementation and extension (including an Agent track).

## Repository layout

```text
SysOrchestraBench/
  README.md
  CITATION.cff
  LICENSE
  env.py                      # global paths (no secrets)
  docs/                       # concepts, taxonomy, construction, eval
  schema/                     # QA task JSON schema
  prompts/                    # generator / reviewer / evaluator prompts
  templates/                  # paper distill templates
  src/sysorchestra/           # CUQ eval, Elo helpers, judge client stubs
  tracks/
    qa/data/sample/{cuq,saq,taq}/   # small public samples
    agent/
      tasks/                  # Harbor-style executable tasks (authoritative)
      scripts/                # scenario generators, etc.
      logs/                   # local Harbor tee logs
      submissions/            # packaged submissions
  homework/                   # Windows junctions → tracks/agent/* (compat)
  terminal-bench-3/           # local Harbor harness (optional dependency)
```

## Quick start

### QA track (sample)

```bash
# Validate sample task JSON against schema (requires jsonschema)
pip install jsonschema
python -m sysorchestra.validate_samples

# Score CUQ answers against gold (exact match)
python -m sysorchestra.cuq_eval tracks/qa/data/sample/cuq
```

Set `PYTHONPATH=src` (or `pip install -e .` when a packaging file is present).

### Agent track (Harbor)

```bash
# From repo root; paths also work via homework/ junctions
python .cursor/skills/tb-harbor-runner/scripts/check_lf.py tracks/agent/tasks/edge-ms-delay-sla --fix

# Prefer absolute -p path
harbor run -p <abs>/tracks/agent/tasks/edge-ms-delay-sla -a oracle
harbor run -p <abs>/tracks/agent/tasks/edge-ms-delay-sla -a terminus-2 -m gpt-5.5
```

API keys: use session env vars only (`OPENAI_API_KEY`, `OPENAI_BASE_URL`). Never commit secrets.

## Documentation

- [Overview](docs/overview.md)
- [Microservice basics](docs/microservice-basics.md)
- [Task taxonomy](docs/task-taxonomy.md)
- [Construction pipeline](docs/construction.md)
- [Evaluation](docs/evaluation.md)
- [Agent track](docs/agent-track.md)

## Status

- **QA**: schema + prompts + public samples (scaffold); full 300-task release and judge pipeline TBD.
- **Agent**: `edge-ms-delay-sla` (delay + load SLA, dual-stage) verified with Harbor; `broken-daily-revenue` archived as reference.

## Citation

See [CITATION.cff](CITATION.cff). Prefer citing the SysOrchestraBench paper when the public bibliographic entry is finalized.

## License

Apache-2.0 — see [LICENSE](LICENSE).
