# Agent bank integration

The local `integration/agent-bank` branch starts at public snapshot `bbbfb263`. It projects just the approved task directories from the pinned candidate revisions in [release-bank.json](release-bank.json). The candidate commits and worktrees retain their own histories. The integration history contains the selected package projection. Public representative `edge-ms-delay-sla` and archived `broken-daily-revenue` are retained byte-for-byte and excluded from formal counts.

| Track | Standard | Advanced | Total | Pinned candidate |
| --- | ---: | ---: | ---: | --- |
| CUQ | 50 | 50 | 100 | `f8efd0f` |
| SAQ | 50 | 50 | 100 | `9c4d030` |
| TAQ | 50 | 50 | 100 | `f744e22` |

The local release candidate comprises 300 tasks mapped one-to-one to the formal source IDs. Nine SAQ and six CUQ original candidates, plus two TAQ pilots, stay on their candidate branches. One TAQ pilot is a near-duplicate of formal SAQ 27. Only task-specific frozen inputs, fixtures, reference solutions and verification code are projected. Internal source exports, experimental run inputs and raw logs stay outside the tracked tree.

The manifest records provenance, package hashes and validation levels. CUQ records 83 tasks with verified common criteria and 17 restricted. SAQ records 81 with verified common criteria, 14 with shared subsets and 5 awaiting adjudication, with 6 partial adaptations. TAQ has 5 explicitly recomputed full-scope tasks, 16 restricted to named metrics and 7 baseline-only tasks. The previous 72 TAQ records retain task-specific review notes and remain `review_required` for static pairing because their metadata lacks an explicit pairing scope. No new model-paired observations are produced by Oracle runs.

## Reproduction

From the repository root, with Python 3.11 or later:

```powershell
python -B tracks/agent/scripts/integrate_bank.py check
python -B tracks/agent/scripts/check_release_offline.py --evidence tracks/agent/release-offline-evidence.json
```

For an updated candidate, resolve the new commit locally and pass its pin to `ingest`, with the formal snapshot supplied as an external read-only file:

```powershell
python -B tracks/agent/scripts/integrate_bank.py ingest --source ../benchmarking-source/static-qa-private.json --taq <commit>
```

The importer rejects dropped task directories, ID collisions, packages outside the allowlist, known credential patterns, evidence gaps and mismatched source classifications. Same-path updates are re-exported from the new pin and revalidated. Re-run the offline suite and appropriate Harbor smoke runs after ingest. New candidate evidence must use the existing ledgers or evidenced TAQ report structure. The source records are read to confirm identifiers, type, difficulty and paper ID.

The offline suite materializes each Oracle payload and runs the independent verifier with the accepted payload, a wrong schema, malformed JSON and a missing deliverable. This supplements the targeted candidate negatives referenced by hash in the manifest. Harbor runs the actual oracle shell, environment and separate verifier. Use `PYTHONUTF8=1` and the Docker Desktop Linux named pipe on this Windows host.

The initial 272-task evidence remains available as historical smoke evidence. For the 300-task release, run the offline suite and Harbor against the frozen task commit. The per-task release report records both outcomes and links trials to local job directories.

```powershell
$env:PYTHONUTF8='1'
$env:DOCKER_HOST='npipe:////./pipe/dockerDesktopLinuxEngine'
$harbor='../edge-ms-delay-sla-repro/.venv/Scripts/harbor.exe'
& $harbor run -p tracks/agent/tasks -x edge-ms-delay-sla -x broken-daily-revenue -a oracle -o tracks/agent/jobs/release-3b38582 --job-name formal-300 -n 4 -r 0
python -B tracks/agent/scripts/summarize_release.py --commit 3b38582 --offline tracks/agent/jobs/release-offline-3b38582.json --job tracks/agent/jobs/release-3b38582/formal-300 --output tracks/agent/jobs/release-3b38582/report.json --pending tracks/agent/jobs/release-3b38582/pending.txt
```
