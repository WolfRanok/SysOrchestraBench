<p align="center">
  <img src="docs/assets/banner.jpg" alt="SysOrchestraBench" width="920"/>
</p>

<h1 align="center">SysOrchestraBench</h1>

<p align="center">
  <b>A dual-track benchmark for microservice orchestration</b><br/>
  Conceptual reasoning (CUQ / SAQ / TAQ) · Interactive agents under verifiers
</p>

<p align="center">
  <a href="#dual-track-design"><img src="https://img.shields.io/badge/tracks-QA_%2B_Agent-0B1220?style=for-the-badge&labelColor=2DD4BF&color=0B1220" alt="Dual track"/></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-Apache%202.0-38BDF8?style=for-the-badge&labelColor=0B1220" alt="License"/></a>
  <a href="docs/overview.md"><img src="https://img.shields.io/badge/docs-overview-94A3B8?style=for-the-badge&labelColor=0B1220" alt="Docs"/></a>
  <a href="CITATION.cff"><img src="https://img.shields.io/badge/cite-CITATION.cff-64748B?style=for-the-badge&labelColor=0B1220" alt="Cite"/></a>
</p>

<p align="center">
  <a href="#quick-start">Quick Start</a> ·
  <a href="#task-taxonomy">Task Taxonomy</a> ·
  <a href="#evaluation-protocol">Evaluation</a> ·
  <a href="#repository-layout">Layout</a> ·
  <a href="#citation">Citation</a>
</p>

---

## Why SysOrchestraBench?

Modern cloud–edge systems are rarely a single service. They are **graphs of microservices** that must be placed, routed, scaled, and operated under tight **latency / load / reliability** constraints. Large language models are increasingly asked to reason about these systems—yet existing LLM evals often stop at generic coding or trivia, missing the **orchestration** skill stack.

**SysOrchestraBench** is built for that gap:

| Principle | What it means in practice |
|-----------|---------------------------|
| **Authenticity** | Tasks reflect real orchestration concerns: topology, SLA, capacity, failure modes, edge/MEC trade-offs |
| **Difficulty** | Prefer *structural* multi-step reasoning and staged failure over trivia or “bigger CSV” |
| **Verifiability** | Exact match where possible; rubric + LLM-as-Judge where needed; separate Oracle/verifier for agents |

This repository is the **open implementation and extension** of the SysOrchestraBench agenda: a first-class **QA track** (CUQ / SAQ / TAQ) **and** an **Agent track** (Harbor / Terminal-Bench–style executable tasks). Both tracks are peers—not an afterthought.

> Status: public scaffold (schema, docs, samples, eval stubs, Agent exemplars). Full QA release scale and hosted leaderboard are planned follow-ups.

---

## Dual-track design

<p align="center">
  <img src="docs/assets/dual-track.svg" alt="Dual-track architecture: QA and Agent" width="920"/>
</p>

### Track A — QA (conceptual & analytical)

Static items distilled from literature and operational practice:

| Type | Full name | Answer form | Scoring |
|------|-----------|-------------|---------|
| **CUQ** | Closed-ended Unique-answer Questions | Multiple choice / unique short token | Exact match |
| **SAQ** | Short-Answer Questions | Number or short structured string | Exact / tolerance (+ optional judge) |
| **TAQ** | Trade-off Analysis Questions | Free-form analysis | LLM-as-Judge + pairwise Elo |

QA measures whether a model **knows**, **can compute**, and **can argue** under microservice constraints.

### Track B — Agent (interactive & executable)

Harbor-style environments where the model must **edit artifacts, run commands, and pass a separate verifier**:

- **Oracle** must achieve reward `1.0` (task is solvable).
- **Agent** runs report reward and interaction depth (`effective_steps`).
- Exam rooms must not leak plaintext gold; solutions live under `solution/` only.

Agent measures whether a model can **produce a verifiable artifact** under feedback—not just talk about orchestration.

```mermaid
flowchart LR
  subgraph QA["QA Track"]
    L[Literature / Ops] --> D[Distill + Generate]
    D --> E[Expert Validate]
    E --> F[Freeze CUQ/SAQ/TAQ]
    F --> S[Score: Exact / Judge / Elo]
  end
  subgraph AG["Agent Track"]
    T[Task Scaffold] --> O[Oracle Pass]
    O --> A[Agent Run]
    A --> R[Trajectory + Harden]
    R --> V[Re-verify]
  end
```

---

## Task taxonomy (at a glance)

**Shared topic tags** (non-exhaustive):  
`placement` · `routing` · `autoscaling` · `sla-latency` · `sla-load` · `reliability` · `observability` · `edge-mec` · `consistency` · `capacity-planning`

**QA item contract** (see [`schema/task.schema.json`](schema/task.schema.json)):

- `id`, `type`, `topic`, `stem`, optional `choices` / `gold` / `tolerance` / `judge_rubric`
- Public stems must not spoil gold answers
- Construction prompts live in [`prompts/`](prompts/)

**Agent task contract**:

| Path | Role |
|------|------|
| `instruction.md` | Symptom / goal oriented brief |
| `environment/` | Exam room (no gold) |
| `solution/` | Oracle-only reference |
| `tests/` | Separate verifier |
| `task.toml` | Timeouts, artifacts, mode |

---

## Evaluation protocol

<p align="center">
  <img src="docs/assets/pipeline.svg" alt="Construction and evaluation pipeline" width="920"/>
</p>

### QA metrics

- **CUQ** — normalize to a choice token; exact match against `gold`; report accuracy.
- **SAQ** — exact match with documented absolute/relative tolerance; format judge only when needed.
- **TAQ** — rubric bullets scored by an LLM judge; pairwise comparisons aggregated with Elo (or Bradley–Terry). Always record judge model + prompt version.

Minimal tooling is already in-tree:

```bash
PYTHONPATH=src python -m sysorchestra.validate_samples
PYTHONPATH=src python -m sysorchestra.cuq_eval tracks/qa/data/sample/cuq
```

### Agent metrics

| Signal | Meaning |
|--------|---------|
| Oracle reward | Solvability |
| Agent reward | Passing artifact under the same verifier |
| `effective_steps` | Agent turns with ≥1 non-`mark_task_complete` tool call (multiple shells in one turn still count as **1**) |

Inspect trajectories with:

```bash
python .cursor/skills/tb-trajectory-analyzer/scripts/inspect_trajectory.py <path-to-trajectory.json>
```

---

## Featured Agent exemplar

**[`edge-ms-delay-sla`](tracks/agent/tasks/edge-ms-delay-sla/)** — edge microservice **placement** under **delay + load SLA**, with a **dual-stage** unlock:

- Calibrated scenarios (programmatic freeze; no RL training required to solve).
- Opaque evaluation engine in the exam room; gold deployments stay in Oracle assets.
- Design target: force iterative diagnose → act → re-measure loops (not one-shot file rewrite).

Reference (archived): [`broken-daily-revenue`](tracks/agent/tasks/broken-daily-revenue/) — useful historically; strong agents often finish in few interactive steps, illustrating why Agent difficulty must be *structural*.

---

## Quick start

### 1) Environment

```bash
git clone https://github.com/WolfRanok/SysOrchestraBench.git
cd SysOrchestraBench
pip install -e .
# or: pip install jsonschema && export PYTHONPATH=src
```

> Secrets: set `OPENAI_API_KEY` / `OPENAI_BASE_URL` in the **session environment** only. Never commit keys.

### 2) QA samples

```bash
python -m sysorchestra.validate_samples
python -m sysorchestra.cuq_eval tracks/qa/data/sample/cuq
```

### 3) Agent task (Harbor)

Requires a local Harbor / Terminal-Bench harness (optional checkout; not shipped as the public face of this repo).

```bash
python .cursor/skills/tb-harbor-runner/scripts/check_lf.py tracks/agent/tasks/edge-ms-delay-sla --fix

harbor run -p /abs/path/tracks/agent/tasks/edge-ms-delay-sla -a oracle
harbor run -p /abs/path/tracks/agent/tasks/edge-ms-delay-sla -a terminus-2 -m gpt-5.5
```

On Windows, all `.sh` files must use **LF** line endings or the verifier may fail with `required file not found`.

---

## Repository layout

```text
SysOrchestraBench/
├── README.md
├── LICENSE · CITATION.cff · CONTRIBUTING.md · pyproject.toml
├── env.py                          # global paths (no secrets)
├── docs/
│   ├── assets/                     # banner & diagrams
│   ├── overview.md
│   ├── microservice-basics.md
│   ├── task-taxonomy.md
│   ├── construction.md
│   ├── evaluation.md
│   └── agent-track.md
├── schema/task.schema.json
├── prompts/                        # generator · reviewer · evaluator
├── templates/paper_distill.md
├── src/sysorchestra/               # validate · CUQ eval · Elo · judge stub
└── tracks/
    ├── qa/data/sample/{cuq,saq,taq}/
    └── agent/
        ├── tasks/                  # authoritative executable tasks
        └── scripts/                # scenario generators / calibration
```

Local-only (gitignored): Harbor checkout, reference code trees, tee logs, submission zips.

---

## Documentation map

| Doc | Contents |
|-----|----------|
| [Overview](docs/overview.md) | Dual-track vision & principles |
| [Microservice basics](docs/microservice-basics.md) | Shared vocabulary for authors |
| [Task taxonomy](docs/task-taxonomy.md) | CUQ / SAQ / TAQ / Agent contracts |
| [Construction](docs/construction.md) | Distill → validate → freeze |
| [Evaluation](docs/evaluation.md) | Scoring & anti-leak rules |
| [Agent track](docs/agent-track.md) | Paths, workflow, skills |

---

## Roadmap (high level)

- [x] Dual-track repository identity & docs
- [x] QA schema + construction/eval prompts + public micro-samples
- [x] Minimal `sysorchestra` tooling (validate, CUQ exact match, Elo stub)
- [x] Agent exemplar (`edge-ms-delay-sla`) under Harbor verification
- [ ] Scaled QA release (paper-scale CUQ/SAQ/TAQ) with frozen splits
- [ ] Full SAQ/TAQ judge pipeline + reproducible Elo leaderboard scripts
- [ ] Additional Agent tasks across placement / reliability / capacity themes
- [ ] Packaged releases & citation bibtex once the paper entry is public

---

## Contributing

Please read [CONTRIBUTING.md](CONTRIBUTING.md). Short version:

1. New QA items must pass `validate_samples` and avoid stem leakage.
2. New Agent tasks must Oracle-pass before claiming solvability.
3. Prefer `tracks/agent/...` paths in new docs; do not vendor huge harness trees into PRs.

---

## Citation

If you use SysOrchestraBench, please cite this repository ([`CITATION.cff`](CITATION.cff)) and the SysOrchestraBench paper when the public bibliographic record is available.

```bibtex
@software{sysorchestrabench,
  title        = {SysOrchestraBench},
  author       = {{SysOrchestraBench Contributors}},
  year         = {2026},
  url          = {https://github.com/WolfRanok/SysOrchestraBench},
  license      = {Apache-2.0}
}
```

---

## License

Apache License 2.0 — see [LICENSE](LICENSE).

---

<p align="center">
  <sub>Built for rigorous evaluation of microservice orchestration intelligence — not leaderboard theater.</sub>
</p>
