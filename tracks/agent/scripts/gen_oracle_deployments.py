# 把标定得到的两阶段部署写入 solution/（仅 Oracle 可见，不进 environment）。
from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TASK = ROOT / "tasks" / "edge-ms-delay-sla"
ENV = TASK / "environment"
SOL = TASK / "solution"
TESTS = TASK / "tests"

sys.path.insert(0, str(ENV))
sys.path.insert(0, str(SOL))

from mec_core import evaluate, load_scenario  # noqa: E402

spec = importlib.util.spec_from_file_location("gen", ROOT / "scripts" / "gen_edge_ms_scenario.py")
gen = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(gen)


def main() -> None:
    # stage1：复用当前冻结场景，重新标定得到部署
    sc1 = load_scenario(json.loads((ENV / "scenario.json").read_text(encoding="utf-8")))
    # 临时放宽以便搜索，再用文件内 SLA 验收
    sla_d, sla_l = sc1["sla_delay"], sc1["sla_load"]
    sc1_soft = json.loads(json.dumps(sc1))
    sc1_soft["sla_delay"] = 1e9
    sc1_soft["sla_load"] = 1e9
    r1 = gen.calibrate(sc1_soft)
    dep1 = r1["improved_deployment"]
    sc1["sla_delay"], sc1["sla_load"] = sla_d, sla_l
    ev1 = evaluate(sc1, dep1)
    if not ev1["meets_sla"]:
        # 用 calibrate 自带 SLA 的场景重跑
        built = gen.build_scenario(42)
        r1 = gen.calibrate(built)
        # 若与冻结 SLA 不一致，以冻结场景为准再搜
        dep1 = r1["improved_deployment"]
        ev1 = evaluate(sc1, dep1)
    if not ev1["meets_sla"]:
        raise SystemExit(f"stage1 oracle dep fails frozen SLA: {ev1}")

    sc2 = load_scenario(json.loads((TESTS / "scenario_stage2.json").read_text(encoding="utf-8")))
    sla2_d, sla2_l = sc2["sla_delay"], sc2["sla_load"]
    sc2_soft = json.loads(json.dumps(sc2))
    sc2_soft["sla_delay"] = 1e9
    sc2_soft["sla_load"] = 1e9
    r2 = gen.calibrate(sc2_soft)
    dep2 = r2["improved_deployment"]
    sc2["sla_delay"], sc2["sla_load"] = sla2_d, sla2_l
    ev2 = evaluate(sc2, dep2)
    if not ev2["meets_sla"]:
        raise SystemExit(f"stage2 oracle dep fails frozen SLA: {ev2}")

    out = {
        "stage1": {"deployment": dep1, "metrics": ev1},
        "stage2": {"deployment": dep2, "metrics": ev2},
    }
    path = SOL / "oracle_deployments.json"
    path.write_text(json.dumps(out, indent=2), encoding="utf-8")
    print("wrote", path)
    print("stage1", ev1["total_delay"], ev1["load_balance"], ev1["meets_sla"])
    print("stage2", ev2["total_delay"], ev2["load_balance"], ev2["meets_sla"])


if __name__ == "__main__":
    main()
