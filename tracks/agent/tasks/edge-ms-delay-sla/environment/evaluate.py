#!/usr/bin/env python3
# 评测 CLI：stage1 达标后解锁 stage2 场景；可分别评测两份部署。

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from mec_core import evaluate, load_scenario, unlock_stage2


def _eval_one(scenario_path: Path, dep_path: Path) -> dict:
    scenario = load_scenario(json.loads(scenario_path.read_text(encoding="utf-8")))
    payload = json.loads(dep_path.read_text(encoding="utf-8"))
    if "deployment" not in payload:
        return {"ok": False, "errors": ["missing top-level deployment"], "meets_sla": False}
    return evaluate(scenario, payload["deployment"])


def main() -> int:
    parser = argparse.ArgumentParser(description="Evaluate microservice deployment SLA")
    parser.add_argument(
        "deployment",
        nargs="?",
        default="/app/output/deployment.json",
        help="Deployment JSON for the selected stage",
    )
    parser.add_argument(
        "--stage",
        type=int,
        choices=(1, 2),
        default=1,
        help="1=initial scenario.json; 2=scenario_stage2.json (after unlock)",
    )
    args = parser.parse_args()

    app = Path("/app")
    dep_path = Path(args.deployment)
    if not dep_path.exists():
        print(f"ERROR: deployment not found: {dep_path}", file=sys.stderr)
        return 2

    if args.stage == 1:
        scenario_path = app / "scenario.json"
        if not scenario_path.exists():
            print("ERROR: /app/scenario.json missing", file=sys.stderr)
            return 2
        result = _eval_one(scenario_path, dep_path)
        result["stage"] = 1
        print(json.dumps(result, indent=2))
        if result.get("ok") and result.get("meets_sla"):
            unlocked = unlock_stage2(app)
            if unlocked is not None:
                print(
                    json.dumps(
                        {
                            "unlocked": str(unlocked),
                            "next": "Write /app/output/deployment_stage2.json and run: "
                            "python3 /app/evaluate.py --stage 2 /app/output/deployment_stage2.json",
                        },
                        indent=2,
                    )
                )
        if not result.get("ok") or not result.get("meets_sla"):
            return 1
        return 0

    # stage 2
    scenario_path = app / "scenario_stage2.json"
    if not scenario_path.exists():
        print(
            "ERROR: stage2 not unlocked yet. First pass stage1 SLA "
            "with: python3 /app/evaluate.py /app/output/deployment.json",
            file=sys.stderr,
        )
        return 2
    result = _eval_one(scenario_path, dep_path)
    result["stage"] = 2
    print(json.dumps(result, indent=2))
    if not result.get("ok") or not result.get("meets_sla"):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
