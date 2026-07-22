---
name: tb-task-hardener
description: >-
  Applies difficulty hardenings to homework Terminal-Bench tasks (reduce spoilers,
  add coupled bugs, sync copies). Use when increasing task difficulty, 加难,
  hardening after trajectory analysis, or implementing analyzer suggestions.
---

# Terminal-Bench Task Hardener

本 skill **负责改题加难**（权威目录 `tracks/agent/tasks/<name>/`；`homework/tasks/` 兼容联接）。  
诊断建议来自 `tb-trajectory-analyzer`；改完用 `tb-harbor-runner` 再验证。

## 三角色分工

| Skill | 职责 |
|-------|------|
| `tb-harbor-runner` | 跑 Oracle / Agent，取证 |
| `tb-trajectory-analyzer` | 读轨迹，**只出建议** |
| `tb-task-hardener`（本 skill） | **落地改文件**加难，并同步副本 |

## 脚本沉淀约定（所有 TB skills 通用）

执行本业务时若写出可复用逻辑，**必须**落盘到对应 skill 的 `scripts/`，并在该 skill 的 `SKILL.md`「Utility scripts」中登记一行用法。不要把一次性脚本堆在仓库根目录。

## Utility scripts

在仓库根执行（或 `cd` 到 scripts 目录）：

```bash
# 作业权威目录 → TB3 tasks 副本（改题后默认做一次）
python .cursor/skills/tb-task-hardener/scripts/sync_task_copy.py broken-daily-revenue

# 反向（仅当用户明确以 TB3 副本为准时）
python .cursor/skills/tb-task-hardener/scripts/sync_task_copy.py broken-daily-revenue --direction to-homework

# 扩造 environment/data + tests/data（默认可复现）
python .cursor/skills/tb-task-hardener/scripts/generate_revenue_data.py --orders 1500 --seed 42

# SPEC去菜谱化 + lib间接层 + spot audit
python .cursor/skills/tb-task-hardener/scripts/apply_spec_scatter_harden.py

# 分阶段假绿 spot（smoke vs --full strict）+ 再收 SPEC/instruction
python .cursor/skills/tb-task-hardener/scripts/apply_phased_spot_harden.py

# 消除 spot 金标泄漏（digest-only）+ 清 P1 剧透
python .cursor/skills/tb-task-hardener/scripts/apply_despoil_audit.py
```

后续可在此目录追加：`strip_spoilers` 检查清单脚本、对比 oracle/solution 差异等。

## 何时动手

1. 用户明确说「加难 / 按建议改 / harden」
2. 或已确认采纳 analyzer 的若干条建议
3. **不要**在仅分析轨迹时偷偷改题

## 加难手段（优先序）

1. **减剧透**：削弱 `instruction.md` 症状细节、`LAST_RUN.log` / `NOTES.md` 里的点名线索；保留「有问题、要对照 SPEC」的真实运维感
2. **加耦合**：修 A 才暴露 B；共享错误假设（时区、SKU、状态、定价）跨模块
3. **诱饵**：错误但合理的注释 / `config.json` 与 SPEC 冲突（SPEC 仍为权威且只读）
4. **数据边界**：DST、前导零 SKU、跨日 UTC、退货边缘行——必须仍能由 Oracle + SPEC 唯一确定
5. **验证**：保持结果导向（重算 CSV / 只读检查）；禁止为卡住 Agent 绑定实现细节

避免：对抗单次模型失败的 trivia；为刷 step 堆无关子任务；抄官方题资产。

## 执行清单

```text
[ ] 读清 analyzer 建议 / 用户指定项
[ ] 只改 tracks/agent/tasks/<name>/（environment / instruction / 必要时 solution+tests 对齐）
[ ] solution/ 与 tests/ 仍能证明可解且断言 SPEC 结果
[ ] 所有 .sh 保持 LF（可用 runner 的 check_lf.py --fix）
[ ] sync_task_copy.py → TB3 副本
[ ] 提示用户：下一步 tb-harbor-runner 跑 oracle，通过后再跑 agent
```

## 改完对用户的短报告

```markdown
## Hardening applied
- task: tracks/agent/tasks/<name>/
- changes:
  1. …
  2. …
- synced to TB3: yes/no
- NOT done: oracle/agent（交 runner）
- risk notes: …
```

## 停手条件

Agent 有效 step 常 ≥ `env.py` 的 `TARGET_MIN_STEPS`（默认 15），且 Oracle 仍为 1.0、题仍真实可解 → **停止加难**，转入打包提交。

## 禁止

- 不改官方参考题（hello-world 等）
- 不把 API key 写入任务或脚本
- 不在未跑 Oracle 的情况下宣称「加难成功」
