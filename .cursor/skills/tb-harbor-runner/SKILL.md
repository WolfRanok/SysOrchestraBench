---
name: tb-harbor-runner
description: >-
  Runs Harbor oracle/agent trials for Terminal-Bench tasks under this benchmark
  repo: LF checks, harbor run, and short job reports. Use when the user asks to
  run oracle, terminus-2, gpt-5.5, harbor run, or验证题目可解性.
---

# Terminal-Bench Harbor Runner

本 skill **只负责跑题取证**，不改题、不加难。  
分析用 `tb-trajectory-analyzer`；落地加难用 `tb-task-hardener`。

## 脚本沉淀约定

跑题过程中若出现可复用逻辑（LF、汇总 job、批量跑等），写入本目录 `scripts/`，并在下方 **Utility scripts** 登记。禁止把临时脚本堆在仓库根目录。

## 路径约定

- 仓库根：SysOrchestraBench（本项目）
- 官方仓工作目录：`terminal-bench-3/terminal-bench-3/`（Harbor 通常在此 cwd 执行）
- **Agent 题目权威目录**：`tracks/agent/tasks/<task-name>/`（`homework/tasks/` 为兼容联接）
- 全局参数：根目录 `env.py`（`TB3_ROOT`、`AGENT_TASKS` / `HOMEWORK_TASKS`、默认 agent/model）

跑题时，`-p` 优先指向 **`tracks/agent/tasks/<task-name>` 的绝对路径**。改题后应先经 hardener 同步 TB3 副本（若你用相对 `tasks/` 路径跑）。

## 日志落盘

用 `Tee-Object` / 重定向保存 Harbor 终端输出时，路径必须在 **`tracks/agent/logs/`**（见 `env.py` 的 `AGENT_LOGS` / `HOMEWORK_LOGS`）。例如：

```powershell
$logDir = "C:\Users\17627\Desktop\work_jz\work\benchmark\tracks\agent\logs"
New-Item -ItemType Directory -Force -Path $logDir | Out-Null
harbor run -p <task> -a oracle 2>&1 | Tee-Object "$logDir\oracle_<tag>.txt"
```

禁止把 `oracle_*.txt` / `agent_*.txt` 写到仓库根目录。正式评测产物仍以 `jobs/` 为准；`tracks/agent/logs/` 只作本地可读副本。

## Utility scripts

```bash
# 检查 .sh 是否全为 LF；加 --fix 则原地转换
python .cursor/skills/tb-harbor-runner/scripts/check_lf.py <task-dir>
python .cursor/skills/tb-harbor-runner/scripts/check_lf.py <task-dir> --fix

# 汇总 jobs/ 最新一次或指定 job：reward / exception / trajectory 粗信息
python .cursor/skills/tb-harbor-runner/scripts/summarize_job.py <TB3_ROOT>/jobs
python .cursor/skills/tb-harbor-runner/scripts/summarize_job.py <TB3_ROOT>/jobs/<timestamp>

# 默认并行跑 Oracle + Agent（推荐「两边都要」时用）；日志进 tracks/agent/logs/
python .cursor/skills/tb-harbor-runner/scripts/run_oracle_and_agent.py broken-daily-revenue
python .cursor/skills/tb-harbor-runner/scripts/run_oracle_and_agent.py broken-daily-revenue --serial
python .cursor/skills/tb-harbor-runner/scripts/run_oracle_and_agent.py broken-daily-revenue --fail-fast-oracle --serial
```

## 并行策略（Oracle + Agent）

**可以同时跑。** Harbor 每次写入带时间戳的 `jobs/<stamp>/`，Oracle 与 Agent 是两套独立容器/试次，不互相覆盖结果。

| 模式 | 何时用 |
|------|--------|
| **并行（默认）** | 用户要「oracle + agent 一起取证」；墙钟时间接近 max(oracle, agent) |
| **串行 `--serial`** | Docker 内存紧张、或必须先确认 Oracle=1.0 再花 API（可加 `--fail-fast-oracle`） |
| **只跑一侧** | `--skip-oracle` / `--skip-agent` |

注意：

- 并行时两边会**同时占 Docker CPU/内存**；本机吃紧再改串行
- 并行必须使用不同 `--job-name`（`run_oracle_and_agent.py` 已自动加），否则会因同一秒 `jobs/<timestamp>` 冲突报 `FileExistsError`
- 并行**不会**因 Oracle 失败而取消 Agent（要 fail-fast 请用 `--serial --fail-fast-oracle`）
- Agent 仍需 `OPENAI_API_KEY`；不要并行启动两套相同 Agent 刷同一题（浪费配额）

Agent 执行时若用户同时要求 Oracle：优先调用 `run_oracle_and_agent.py`（并行），而不是先oracle再agent 的纯串行手工两次。

## 前置检查（每次跑之前）

1. `$env:Path` 含 `~\.local\bin`；`$env:PYTHONUTF8 = "1"`
2. `harbor --version` 可用；Docker 可用
3. Agent 跑需要 `$env:OPENAI_API_KEY`；可选 `$env:OPENAI_BASE_URL`。**禁止**把 key 写入任何文件
4. 任务目录必备：`instruction.md`、`task.toml`、`environment/`、`solution/`、`tests/`
5. 先跑 `check_lf.py`（有 CRLF 则 `--fix`）

## 标准命令

```powershell
harbor run -p <task-abs-or-rel> -a oracle
harbor run -p <task-abs-or-rel> -a terminus-2 -m gpt-5.5
```

超时以 `task.toml` 为准。

## 推荐流程

```text
[ ] check_lf.py
[ ] 需要双边取证 → run_oracle_and_agent.py（默认并行）
    或只要一侧 → harbor run …
[ ] summarize_job.py（分别汇总两个 job）→ 短报告
[ ] 析难点 → analyzer；要改题 → hardener
```

- Oracle 失败：题/测有问题，优先修题；并行时 Agent 结果仍可作参考但提交前须 Oracle=1.0
- RuntimeError / Docker 超时：记为 **infra-exception**，不是模型答错
- 仅在 Docker 资源不足时改用 `--serial`

## 短报告模板

```markdown
## Harbor run report
- task: <path>
- mode: oracle | terminus-2 + <model>
- job: jobs/<timestamp>/
- reward / mean: <0|1|n/a>
- exception: <none|type + 一句话>
- steps hint: <from summarize_job>
- next: analyzer / hardener / stop
```

## 禁止

- 不把 API key 写入 repo 或报告
- 不修改官方参考题；Agent 题权威在 `tracks/agent/tasks/`
- 不在本 skill 内改 `instruction` / 埋 bug
