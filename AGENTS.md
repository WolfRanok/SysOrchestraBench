# SysOrchestraBench — 协作记忆与约定

## 身份

- 本仓库已原地定位为 **SysOrchestraBench**（微服务编排双轨基准）。
- **QA 轨**与 **Agent 轨双轨并重**，不是「作业附赠」。
- 工作目录：`C:\Users\17627\Desktop\work_jz\work\benchmark`
- 全局参数：根目录 `env.py`（`PROJECT_NAME`、`QA_*`、`AGENT_*`；`HOMEWORK_*` 为兼容别名）

## 目录（权威）

| 用途 | 路径 |
|------|------|
| QA 样例 | `tracks/qa/data/sample/{cuq,saq,taq}/` |
| QA schema | `schema/task.schema.json` |
| 提示词 | `prompts/` |
| Python 包 | `src/sysorchestra/` |
| Agent 题目 | `tracks/agent/tasks/` |
| Agent 日志/脚本/提交 | `tracks/agent/{logs,scripts,submissions}/` |
| 兼容旧路径 | `homework/*` → junction → `tracks/agent/*` |
| Harbor 仓 | `terminal-bench-3/terminal-bench-3/` |

## 当前主线（2026-07-22）

1. **开源骨架**：文档 / schema / 样例 CUQ·SAQ·TAQ / 最小评测代码 — 进行中。
2. **Agent 题**：`edge-ms-delay-sla` 已通过（Oracle 1.0；Agent reward 1.0，**effective_steps=16**）；`broken-daily-revenue` 暂停加难，仅作参考。
3. Git 推远程：仅当用户明确要求时再做。

## Agent 轨作业要求（仍适用）

- Oracle：`harbor run -p <任务目录> -a oracle` → reward 1.0。
- Agent：`harbor run -p <任务目录> -a terminus-2 -m gpt-5.5`。
- **有效 step**：`trajectory.json` 中 `source=="agent"` 且该步至少一次非 `mark_task_complete` 的 tool_call；一轮多条 shell 计 **1**。工具：`.cursor/skills/tb-trajectory-analyzer/scripts/inspect_trajectory.py`。
- 汇报步数必须给**整数**。
- `-p` 优先 `tracks/agent/tasks/<name>` 绝对路径（`homework/tasks/<name>` 亦可）。
- `.sh` 必须 LF；API 只用环境变量，禁止写入 repo。

## 首题档案摘要

- `broken-daily-revenue`：强模型少轮通读+重写即可过；堆数据/红鲱鱼抬不高 steps。
- `edge-ms-delay-sla`：Build + 双阶段 + 双 SLA；v4b steps=16；jobs `oracle-20260722_113709` / `agent-20260722_113709`。

## Skills

- `tb-harbor-runner` / `tb-trajectory-analyzer` / `tb-task-hardener`：路径已指向 Agent 轨；旧 `homework/` 写法仍兼容。

## 安全与编码

- API key 不得入库；曾暴露的 key 应轮换。
- 脚本必要处中文注释；根目录保持整洁；可复用逻辑进 skill `scripts/` 或 `src/sysorchestra/`。
- 不修改官方 TB3 参考题；只改本仓 `tracks/` 下资产。
