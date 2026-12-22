"""Summarize local Harbor trials for an immutable release commit."""

import argparse
from hashlib import sha256
import json
from pathlib import Path

from integrate_bank import MANIFEST, git


def main():
    """Write per-item results without copying raw job logs into release history."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--commit", required=True)
    parser.add_argument("--offline", required=True, type=Path)
    parser.add_argument("--job", required=True, action="append", type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--pending", type=Path, help="write unresolved task slugs, one per line")
    args = parser.parse_args()
    revision = git("rev-parse", f"{args.commit}^{{commit}}").decode().strip()
    manifest_path = "tracks/agent/" + MANIFEST.name
    manifest = json.loads(git("show", f"{revision}:{manifest_path}"))
    offline = json.loads(args.offline.read_bytes())
    offline_by_id = {row["source_id"]: row for row in offline["items"]}
    items = {row["id"]: row for row in manifest["items"]}
    if len(offline_by_id) != len(items) or set(offline_by_id) != {i["source_id"] for i in items.values()}:
        raise ValueError("Offline result set differs from the formal release manifest")
    if any(
        (row["oracle_reward"], row["wrong_schema_reward"], row["invalid_json_reward"], row["missing_reward"])
        != (1, 0, 0, 0) for row in offline_by_id.values()
    ):
        raise ValueError("Offline acceptance contains a failed check")
    attempts = {name: [] for name in items}
    for job in args.job:
        config = json.loads((job / "config.json").read_bytes())
        if len(config["agents"]) != 1 or config["agents"][0]["name"] != "oracle" or config["agents"][0]["model_name"]:
            raise ValueError(f"Expected a model-free Harbor Oracle job: {job}")
        for result in sorted(job.glob("*/result.json")):
            row = json.loads(result.read_bytes())
            name = row["task_name"].rsplit("/", 1)[-1]
            if name not in attempts:
                raise ValueError(f"Unexpected trial for {name}")
            exception = row.get("exception_info")
            verification = row.get("verifier_result") or {}
            reward = (verification.get("rewards") or {}).get("reward")
            attempts[name].append({
                "job": job.name,
                "trial": result.parent.name,
                "reward": reward,
                "reward_valid": row.get("reward_valid"),
                "verifier_environment_mode": row.get("verifier_environment_mode"),
                "exception": exception.get("exception_type") if exception else None,
                "harbor_task_checksum": row.get("task_checksum"),
                "started_at": row.get("started_at"),
                "finished_at": row.get("finished_at"),
            })
    results = []
    for name, item in items.items():
        hashes = json.dumps(item["package_sha256"], sort_keys=True, separators=(",", ":")).encode()
        passed = any(a["reward"] == 1 and a["reward_valid"] is True and not a["exception"]
                     and a["verifier_environment_mode"] == "separate" for a in attempts[name])
        results.append({
            "source_id": item["source_id"], "id": name, "type": item["type"],
            "difficulty": item["difficulty"], "task_sha256": sha256(hashes).hexdigest(),
            "offline": offline_by_id[item["source_id"]],
            "harbor_passed": passed, "harbor_attempts": attempts[name],
        })
    summary = {
        "release_commit": revision, "harbor_version": "0.30.0",
        "formal_tasks": len(results), "harbor_passed": sum(r["harbor_passed"] for r in results),
        "offline_seconds": offline["seconds"], "items": results,
    }
    args.output.write_text(json.dumps(summary, indent=2)+"\n", encoding="utf-8", newline="\n")
    if args.pending:
        args.pending.write_text(
            "".join(f"{row['id']}\n" for row in results if not row["harbor_passed"]),
            encoding="utf-8", newline="\n",
        )
    print(f"Harbor Oracle passed: {summary['harbor_passed']}/{len(results)}")
    if summary["harbor_passed"] != len(results):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
