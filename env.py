# SysOrchestraBench 全局参数（禁止写入 API Key）
from pathlib import Path

# 仓库根目录
ROOT = Path(__file__).resolve().parent

# 项目标识
PROJECT_NAME = "SysOrchestraBench"

# Terminal-Bench 3 本地仓（Harbor 常用 cwd；Agent 轨评测依赖）
TB3_ROOT = ROOT / "terminal-bench-3" / "terminal-bench-3"

# ---------- QA 轨 ----------
QA_ROOT = ROOT / "tracks" / "qa"
QA_SAMPLE = QA_ROOT / "data" / "sample"
SCHEMA_TASK = ROOT / "schema" / "task.schema.json"

# ---------- Agent 轨（权威路径）----------
AGENT_ROOT = ROOT / "tracks" / "agent"
AGENT_TASKS = AGENT_ROOT / "tasks"
AGENT_LOGS = AGENT_ROOT / "logs"
AGENT_SCRIPTS = AGENT_ROOT / "scripts"
AGENT_SUBMISSIONS = AGENT_ROOT / "submissions"

# 兼容旧名 homework/*（Windows 下亦有 junction 指向 tracks/agent/*）
HOMEWORK_TASKS = AGENT_TASKS
HOMEWORK_LOGS = AGENT_LOGS
HOMEWORK_SCRIPTS = AGENT_SCRIPTS
HOMEWORK_SUBMISSIONS = AGENT_SUBMISSIONS

# Harbor 默认评测配置
DEFAULT_AGENT = "terminus-2"
DEFAULT_MODEL = "gpt-5.5"
ORACLE_AGENT = "oracle"

# True：用户同时要 Oracle+Agent 时默认并行（见 runner scripts/run_oracle_and_agent.py）
PARALLEL_ORACLE_AGENT = True

# Agent 难度目标：有效 step 下限
# 口径：与环境交互轮次（非 mark_task_complete）；见 tb-trajectory-analyzer
TARGET_MIN_STEPS = 15

# 日营收题造数默认规模（历史参考题 generate_revenue_data.py）
REVENUE_DATA_ORDERS = 1500
REVENUE_DATA_SEED = 42
