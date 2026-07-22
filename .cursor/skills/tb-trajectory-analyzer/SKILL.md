---
name: tb-trajectory-analyzer
description: >-
  Reads Harbor job trajectories and logs for Terminal-Bench tasks, diagnoses
  why a run was too easy or failed, and suggests hardenings only. Use when
  analyzing trajectory.json, trial logs, step counts, or difficulty diagnosis
  (not when applying file edits — use tb-task-hardener for that).
---

# Terminal-Bench Trajectory Analyzer

本 skill **只诊断并给出加难建议**，默认**不改题**。  
跑题：`tb-harbor-runner`；落地改题：`tb-task-hardener`。

## 脚本沉淀约定

分析过程中若写出可复用解析逻辑，写入本目录 `scripts/`，并在下方登记。禁止堆在仓库根目录。

## 有效 step 口径（作业统一）

**主指标 = Agent 与环境交互的轮次（interaction rounds / effective_steps）**

定义：`trajectory.json` 中 `source == "agent"` 且该步至少有一次**非** `mark_task_complete` 的 `tool_call`（通常是 `bash_command`）。

- 一轮里可包含多条 shell（仍计 **1** 个有效 step）
- 仅交卷确认（`mark_task_complete`）**不计**有效 step
- 报告时必须写明确整数，例如：`effective_steps = 5`（目标 ≥ `TARGET_MIN_STEPS`，默认 15）
- 可附带次要数字：`traj_entries`、`mark_complete_only_steps`，但**达标判断只用 effective_steps**

`inspect_trajectory.py` 输出字段：`effective_steps` / `interaction_rounds`。

## Utility scripts

```bash
python .cursor/skills/tb-trajectory-analyzer/scripts/inspect_trajectory.py <job-dir>
python .cursor/skills/tb-trajectory-analyzer/scripts/inspect_trajectory.py <path>/trajectory.json
```

## 输入

`terminal-bench-3/terminal-bench-3/jobs/<timestamp>/`（或用户指定 job）

| 文件 | 用途 |
|------|------|
| `**/reward.txt` | 是否通过 |
| `**/trajectory.json` | 交互轮次与命令序列 |
| metadata / result | 辅助 |
| `**/exception.txt` | infra vs 答题失败 |
| 题面 | `tracks/agent/tasks/<name>/`（`homework/tasks/` 兼容） |

## 分析步骤

1. 分类：pass-too-easy / pass-hard-enough / fail-task / infra-exception
2. 计量：`effective_steps`（目标 ≥15）、是否过早出产物、是否跳过关键探索
3. 对照题面找捷径（剧透、SPEC 菜谱化、缺耦合、验证过松）
4. 输出建议清单 → **交 hardener 落地**（用户确认后）

## 加难原则（建议时遵守）

- 要：减剧透、加耦合、逼探索与 **多轮 run→对账→再修**
- 不要：trivia、刷 step 子任务堆、测试绑死实现
- infra 失败 ≠ 需要加难

## 输出模板

```markdown
## Trajectory diagnosis
- job: <path>
- reward: …
- effective_steps (交互轮次): <整数>（目标 ≥15）
- traj_entries / mark_complete_only: …（次要）
- result class: …

### What the agent did（按交互轮次）
1. …
2. …

### Why easy / hard / failed
- …

### Hardening suggestions（未改文件）
1. …
2. …

### Next
- 用户确认后 → tb-task-hardener
- 再 → tb-harbor-runner
```

## 禁止

- 默认不编辑任务文件（即使用户说「加难」，也应切换/联用 `tb-task-hardener`）
- 不抄官方题资产；不写密钥
- 汇报步数禁止只用「约」；必须给 `effective_steps` 整数
