# SAQ Item 33 容量与成本审计

本地任务 ID 为 `saq-item33-capacity-cost`，改编版本为 `v0.1.0`，Harbor 配置 schema 为 `1.0`。基于 SysOrchestraBench 仓库快照 `bbbfb263ee07f5c1a19ca3adb6fbd685aca81f65` 的 Harbor 目录结构。

## 原题映射

来源为第一项静态研究的英文原稿 *SysOrchestraBench: A System-Level Reasoning Benchmark for LLMs in Microservice Orchestration*，本地论文项目所藏版本的图 6 C.1（PDF 第 14 页，印刷页码 13）将此案例标作 **SAQ Item 33: Satellite Deployment**。原稿 PDF 的 SHA-256 为 `a86ef61d91e80565f5a43bb38a3008a81200e653d650dd2001b6324f2ad4ef59`。按场景、参数、成本推导与参考选择核对后，正式题库条目确认为 `source_id=33`、`paper_id=6`、`SAQ advanced`。

| 项目 | 保留与补充 |
| --- | --- |
| 共享场景和参数 | Precoding 微服务、5 处卫星站点、每实例 20 请求／小时、预测 200、实测 290；两档安全裕量为每处每小时 5／15 请求；增量部署、维护和未服务惩罚费率为 100／20／500。 |
| 原稿计算显式化 | 以一小时为核算窗口，窗口内速率和实例数固定。已有 12 个实例，正式题面已给出此数值。成本用整数单位表示。 |
| 新增执行要求 | 读取冻结 JSON，交付两套方案的结构化审计与选择。独立验证器使用自己保留的输入复算。 |
| 配对状态 | 两方案总成本与最终选择可作为共同判据。逐题配对结果仍需同一模型快照的有效实验记录。 |

## 难度与验收

单阶段，拟为容易至中等的执行任务。计算量小，区分点是用预测量加裕量规划容量、用实测量核算短缺，并仅对新增实例收取部署费用。遗漏短缺惩罚会反转选择。两方案都发生短缺，本题按原稿比较包含惩罚的总成本。

本题的交付计数和扩展方式见[题库清单与分工](../../task-bank.md)。

Oracle 产物列出目标速率 225／275、12／14 个实例、容量 240／280、短缺 50／10、部署费用 0／200、维护费用 240／280、惩罚 25000／5000、总成本 25240／5480，选择 `robust`。验证器逐字段检查整数值及最终选择，并拒绝缺失文件。

## 本地验收结果

从任务目录运行 `python -B -m unittest discover -s tests -p test_verify.py -v`，11 项检查通过。用 Git Bash 离线执行同一套 `solution/solve.sh` 和 `tests/test.sh`，生成的参考产物得到 `reward=1`，遗漏短缺惩罚及缺失交付物均得到 `reward=0`。

Docker 引擎恢复后，使用 `environment/` 和 `tests/` 分别构建镜像。在任务容器运行 `solution/solve.sh`，将产物目录以只读方式挂载到独立验证容器并执行 `tests/test.sh`。禁用容器运行网络后复验，参考解、漏计惩罚和缺失产物分别得到 `1 / 0 / 0`。

Harbor CLI 编排及其读取 reward 的行为仍待实跑。环境就绪后，在任务目录运行 `harbor run -p . -a oracle`。
