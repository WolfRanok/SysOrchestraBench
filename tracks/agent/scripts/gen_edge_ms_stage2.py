# 生成 stage2 冻结场景，并写入 environment/stage2_payload.py（仅评测解锁后落盘）。
from __future__ import annotations

import base64
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TASK = ROOT / "tasks" / "edge-ms-delay-sla"
ENV = TASK / "environment"
TESTS = TASK / "tests"

spec = importlib.util.spec_from_file_location("gen", ROOT / "scripts" / "gen_edge_ms_scenario.py")
gen = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(gen)

sc2 = gen.build_scenario(43)
result = gen.calibrate(sc2)
sc2 = result["scenario"]

(TESTS / "scenario_stage2.json").write_text(json.dumps(sc2, indent=2), encoding="utf-8")
raw = json.dumps(sc2, separators=(",", ":")).encode("utf-8")
b64 = base64.b64encode(raw).decode("ascii")
(ENV / "stage2_payload.py").write_text(
    "# auto-generated stage2 workload blob (not the solution)\n"
    f'STAGE2_B64 = """{b64}"""\n',
    encoding="utf-8",
)

print("stage2 sla_delay", sc2["sla_delay"], "sla_load", sc2["sla_load"])
print("greedy meets", result["greedy"].get("meets_sla"))
print("oracle meets", result["improved"]["meets_sla"])
print("wrote payload + tests/scenario_stage2.json")
