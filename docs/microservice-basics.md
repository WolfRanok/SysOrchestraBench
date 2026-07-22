# Microservice basics (for task authors)

Short shared vocabulary so CUQ/SAQ/TAQ and Agent tasks use consistent terms.

## Service and instance

- A **service** is a logical component (API, worker, cache, gateway).
- An **instance** (or replica) is a running placement of that service on a **node**.
- **Placement** assigns instances to nodes; **routing** decides which instance handles a request.

## Topology and delay

- Requests may traverse multi-hop call graphs.
- End-to-end delay typically combines **network transfer**, **queueing / load**, and **compute**.
- Edge / MEC settings add **geo distance** and heterogeneous node capacity.

## Constraints commonly tested

| Constraint | Typical symptom if violated |
|------------|-----------------------------|
| Latency SLA | P95 / total delay above budget |
| Load / capacity | CPU or concurrency saturation |
| Affinity / anti-affinity | Illegal co-location |
| Dependency order | Cold-start or circular deploy |
| Consistency vs availability | Wrong consistency choice under partition |

## Agent vs QA

- QA asks whether the model **knows / can compute / can argue** the right trade-off.
- Agent asks whether the model can **produce an artifact** (config, deployment map, repaired pipeline) that a verifier accepts under the same constraints.
