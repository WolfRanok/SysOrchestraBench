"""CUQ 精确匹配评分：读取题目 gold 与预测 JSONL/目录。"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[2]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))


def normalize_choice(text: str) -> str:
    """从模型输出中抽出选项字母或短答案。"""
    s = (text or "").strip()
    if not s:
        return ""
    # 优先匹配独立的 A-D
    m = re.search(r"\b([A-Da-d])\b", s)
    if m:
        return m.group(1).upper()
    # 否则取首个非空 token（短答案 CUQ）
    return s.split()[0].strip().strip(".").upper()


def load_cuq_tasks(cuq_dir: Path) -> list[dict]:
    tasks = []
    for path in sorted(cuq_dir.glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        if data.get("type") != "CUQ":
            continue
        tasks.append(data)
    return tasks


def score_predictions(tasks: list[dict], preds: dict[str, str]) -> dict:
    """preds: task_id -> model raw answer string。"""
    correct = 0
    total = 0
    details = []
    for t in tasks:
        tid = t["id"]
        gold = str(t["gold"]).strip().upper()
        raw = preds.get(tid, "")
        pred = normalize_choice(raw)
        ok = pred == gold
        total += 1
        correct += int(ok)
        details.append({"id": tid, "gold": gold, "pred": pred, "ok": ok})
    return {
        "correct": correct,
        "total": total,
        "accuracy": (correct / total) if total else 0.0,
        "details": details,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="CUQ exact-match eval")
    parser.add_argument(
        "cuq_dir",
        type=Path,
        help="含 CUQ JSON 的目录，如 tracks/qa/data/sample/cuq",
    )
    parser.add_argument(
        "--pred",
        type=Path,
        default=None,
        help="可选：JSONL，每行 {\"id\":..., \"answer\":...}；缺省则用 gold 自测应满分",
    )
    args = parser.parse_args(argv)

    tasks = load_cuq_tasks(args.cuq_dir)
    if not tasks:
        print(f"未找到 CUQ: {args.cuq_dir}")
        return 1

    if args.pred is None:
        preds = {t["id"]: str(t["gold"]) for t in tasks}
    else:
        preds = {}
        for line in args.pred.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line:
                continue
            row = json.loads(line)
            preds[row["id"]] = str(row.get("answer", row.get("prediction", "")))

    result = score_predictions(tasks, preds)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
