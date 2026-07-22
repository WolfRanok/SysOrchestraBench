# -*- coding: utf-8 -*-
"""生成 broken-daily-revenue 大规模 CSV（可复现 seed）。

用法（仓库根）:
  python .cursor/skills/tb-task-hardener/scripts/generate_revenue_data.py
  python .cursor/skills/tb-task-hardener/scripts/generate_revenue_data.py --orders 2000 --seed 42
"""
from __future__ import annotations

import argparse
import csv
import random
import shutil
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
TASK = ROOT / "homework" / "tasks" / "broken-daily-revenue"
ENV_DATA = TASK / "environment" / "data"
TEST_DATA = TASK / "tests" / "data"

# 保留能区分 SPEC 规则的手写边界样本（随后追加大批量合成行）
SEED_PRODUCTS = [
    ("00142", "12.50", "Widget Alpha"),
    ("0077", "8.00", "Gadget Beta"),
    ("99001", "100.00", "Premium Cable"),
    ("42", "3.25", "Bare Number SKU"),
    ("08001", "15.75", "Sensor Gamma"),
    ("1001", "22.00", "Bracket Delta"),
]

SEED_ORDERS = [
    # order_line_id, sku, units, status, ordered_at, line_price_usd
    ("L1", "00142", 4, "completed", "2024-03-01T04:30:00Z", "1.00"),
    ("L2", "00142", 2, "completed", "2024-03-01T05:15:00Z", "1.00"),
    ("L3", "0077", 5, "shipped", "2024-03-02T18:00:00Z", "99.00"),
    ("L4", "0077", 3, "cancelled", "2024-03-02T19:00:00Z", "8.00"),
    ("L5", "99001", 1, "completed", "2024-03-03T12:00:00Z", "50.00"),
    ("L6", "42", 10, "completed", "2024-03-04T16:00:00Z", "3.25"),
    ("L7", "00142", 6, "shipped", "2024-03-08T03:30:00Z", "12.50"),
    ("L8", "0077", 2, "completed", "2024-03-07T23:00:00Z", "8.00"),
    ("L9", "99001", 2, "completed", "2024-03-08T04:00:00Z", "100.00"),
    ("L10", "00142", 1, "pending", "2024-03-05T12:00:00Z", "12.50"),
    ("L11", "0077", 4, "completed", "2024-03-01T10:00:00Z", "8.00"),
    ("L12", "42", 3, "shipped", "2024-02-29T20:00:00Z", "3.25"),
    ("L13", "08001", 3, "completed", "2024-03-05T14:00:00Z", "1.50"),
    ("L14", "08001", 2, "shipped", "2024-03-06T02:30:00Z", "1.50"),
    ("L15", "1001", 7, "completed", "2024-03-06T20:00:00Z", "9.99"),
    ("L16", "1001", 1, "shipped", "2024-03-07T04:59:00Z", "9.99"),
    ("L17", "00142", 3, "completed", "2024-03-07T04:30:00Z", "12.50"),
    ("L18", "99001", 1, "cancelled", "2024-03-04T08:00:00Z", "100.00"),
    ("L19", "0077", 8, "completed", "2024-03-03T01:00:00Z", "8.00"),
    ("L20", "08001", 4, "completed", "2024-03-08T04:45:00Z", "15.75"),
    ("L21", "42", 5, "shipped", "2024-03-05T22:00:00Z", "99.00"),
    ("L22", "1001", 2, "completed", "2024-03-02T05:00:00Z", "22.00"),
    ("L23", "00142", 1, "shipped", "2024-03-04T04:59:59Z", "12.50"),
    ("L24", "0077", 2, "pending", "2024-03-06T12:00:00Z", "8.00"),
    ("L25", "99001", 3, "shipped", "2024-03-01T16:00:00Z", "40.00"),
]

SEED_RETURNS = [
    ("L11", 4, "2024-03-02T12:00:00Z"),
    ("L6", 2, "2024-03-05T09:00:00Z"),
    ("L3", 1, "2024-03-03T11:00:00Z"),
    ("L15", 2, "2024-03-07T10:00:00Z"),
    ("L21", 1, "2024-03-06T08:00:00Z"),
    ("L19", 3, "2024-03-04T15:00:00Z"),
]

STATUSES = ["completed", "shipped", "cancelled", "pending"]
# 权重：多数可计入，仍保留噪声
STATUS_WEIGHTS = [0.45, 0.30, 0.15, 0.10]


def _extra_products(rng: random.Random, n: int) -> list[tuple[str, str, str]]:
    """追加目录 SKU（含前导零与无前导零混用）。"""
    out: list[tuple[str, str, str]] = []
    for i in range(n):
        if rng.random() < 0.4:
            sku = f"{rng.randint(1, 999):05d}"
        else:
            sku = str(rng.randint(100, 99999))
        price = f"{rng.uniform(1.5, 120.0):.2f}"
        out.append((sku, price, f"Catalog Item {i+1}"))
    return out


def _rand_ts(rng: random.Random, start: datetime, end: datetime) -> str:
    span = int((end - start).total_seconds())
    dt = start + timedelta(seconds=rng.randint(0, max(span, 1)))
    return dt.strftime("%Y-%m-%dT%H:%M:%SZ")


def generate(n_orders: int, n_extra_products: int, seed: int) -> tuple[list, list, list]:
    rng = random.Random(seed)
    products = list(SEED_PRODUCTS) + _extra_products(rng, n_extra_products)
    # 去重 sku，保留首次
    seen: set[str] = set()
    uniq_products: list[tuple[str, str, str]] = []
    for row in products:
        if row[0] in seen:
            continue
        seen.add(row[0])
        uniq_products.append(row)
    products = uniq_products
    price_map = {s: float(p) for s, p, _ in products}

    orders = list(SEED_ORDERS)
    # 合成窗口略宽于报表周，制造窗外噪声
    win_start = datetime(2024, 2, 27, 0, 0, 0, tzinfo=timezone.utc)
    win_end = datetime(2024, 3, 10, 23, 59, 59, tzinfo=timezone.utc)

    next_id = 26
    while len(orders) < n_orders:
        sku = rng.choice(products)[0]
        units = rng.randint(1, 12)
        status = rng.choices(STATUSES, weights=STATUS_WEIGHTS, k=1)[0]
        # 约 15% 落在美东日界附近（UTC 04:00-06:00）
        if rng.random() < 0.15:
            day = rng.randint(1, 8)
            hour = rng.choice([3, 4, 5, 6])
            minute = rng.randint(0, 59)
            ts = datetime(2024, 3, day, hour, minute, rng.randint(0, 59), tzinfo=timezone.utc)
            ordered_at = ts.strftime("%Y-%m-%dT%H:%M:%SZ")
        else:
            ordered_at = _rand_ts(rng, win_start, win_end)
        catalog = price_map[sku]
        # 多数行价偏离目录价（促销/错误提取）
        if rng.random() < 0.7:
            line = max(0.5, catalog * rng.uniform(0.2, 1.8))
        else:
            line = catalog
        orders.append(
            (f"L{next_id}", sku, units, status, ordered_at, f"{line:.2f}")
        )
        next_id += 1

    returns = list(SEED_RETURNS)
    # 对一部分 completed/shipped 行生成退货
    eligible = [o for o in orders if o[3] in ("completed", "shipped") and o[2] >= 2]
    rng.shuffle(eligible)
    n_ret = max(len(SEED_RETURNS), n_orders // 12)
    for row in eligible[:n_ret]:
        lid, _sku, units, _st, _at, _lp = row
        if any(r[0] == lid for r in returns):
            continue
        returned = rng.randint(1, min(units, 5))
        ret_at = _rand_ts(rng, win_start, win_end)
        returns.append((lid, returned, ret_at))

    return products, orders, returns


def write_csv(path: Path, header: list[str], rows: list) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(header)
        for row in rows:
            w.writerow(row)


def main() -> int:
    parser = argparse.ArgumentParser(description="生成大规模日营收 CSV")
    parser.add_argument("--orders", type=int, default=1500, help="订单行总数（含种子行）")
    parser.add_argument("--extra-products", type=int, default=40, help="额外商品数")
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()

    products, orders, returns = generate(args.orders, args.extra_products, args.seed)

    write_csv(ENV_DATA / "products.csv", ["sku", "unit_price", "product_name"], products)
    write_csv(
        ENV_DATA / "orders.csv",
        ["order_line_id", "sku", "units", "status", "ordered_at", "line_price_usd"],
        orders,
    )
    write_csv(
        ENV_DATA / "returns.csv",
        ["order_line_id", "units_returned", "returned_at"],
        returns,
    )

    # verifier 侧镜像同一份只读数据
    TEST_DATA.mkdir(parents=True, exist_ok=True)
    for name in ("products.csv", "orders.csv", "returns.csv"):
        shutil.copy2(ENV_DATA / name, TEST_DATA / name)

    print(f"wrote {ENV_DATA}")
    print(f"products={len(products)} orders={len(orders)} returns={len(returns)}")
    print(f"mirrored to {TEST_DATA}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
