# Overview

SysOrchestraBench evaluates large language models on **microservice orchestration**: how services are placed, routed, scaled, and constrained under latency, load, reliability, and operational trade-offs.

## Dual tracks

1. **QA track** — Static questions distilled from research and practice:
   - **CUQ** (Closed-ended Unique-answer Questions): multiple choice / short exact answers.
   - **SAQ** (Short-Answer Questions): numeric or short structured answers needing calculation or precise recall.
   - **TAQ** (Trade-off Analysis Questions): open reasoning over competing objectives; judged with LLM-as-Judge and Elo-style ranking.

2. **Agent track** — Executable environments (Harbor / Terminal-Bench style). The model must edit files, run commands, and satisfy a separate verifier (Oracle must pass; agent runs report reward and interaction depth).

Both tracks are **first-class**. QA measures conceptual and analytical coverage at scale; Agent measures interactive competence under feedback.

## Design principles

- **Authenticity**: tasks reflect real orchestration concerns (topology, SLA, capacity, failure modes).
- **Difficulty**: prefer structural multi-step failure / trade-offs over trivia or sheer data size.
- **Verifiability**: CUQ exact match; SAQ/TAQ rubrics + judges; Agent separate tests without leaking gold into the exam environment.

## What this repo is (and is not)

- **Is**: open scaffold for SysOrchestraBench (docs, schema, samples, eval stubs, Agent examples).
- **Is not yet**: a full release of all paper tasks or a production judge leaderboard service.
- Local `terminal-bench-3/` is an optional harness checkout for Agent evaluation, not the public face of the project.
