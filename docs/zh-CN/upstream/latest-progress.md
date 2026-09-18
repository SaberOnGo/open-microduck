# 官方进展与下一步玩法

> 更新：2026-09-18。本页已核对官方发布记录、主线源码和文档；OpenMicroDuck 尚未在本机运行这些新功能，也未完成真机复验。固定版本及原始链接见[来源与许可证](../legal/provenance-and-licenses.md)。

## 最近值得关注什么

| 进展 | 你能用它做什么 | 当前边界 |
|---|---|---|
| **daemon-v0.14.1 已发布**（9 月 17 日） | 手机侧可请求起立、启动策略；修复手机连接期间已绑定手柄的重连问题 | 发布说明已确认；需使用匹配版本的软件与设备 |
| **真实控制软件接入 MuJoCo 已进入 main** | 没有机器人也能研究控制循环、策略、IPC、ToF 与模拟摄像头 | `robotd --sim` 是当前主线功能；不能验证真实总线、BLE 射频、ISP、NPU 或硬件编码器 |
| **多机仿真与容器启动** | 在同一场景研究多只机器人，检查 systemd 服务、更新与回滚流程 | 容器路径需要 Linux/systemd-nspawn；不声称原生 Windows 已验证 |
| **手机 App 文档状态为 built**（9 月 17 日） | 配网、状态、更新和动作控制；视频与连续驾驶使用 WebRTC | 表示官方已有实现文档，不等于本项目已确认商店上架或手机兼容性 |
| **笔记本蓝牙工具 duckctl** | 不依赖已有 Wi-Fi 或 SSH，扫描机器人并查询状态 | 是电脑端客户端；不能将其与机载 `robotctl` 混用 |
| **策略训练与发布链路** | 训练、导出 ONNX、验证输入输出后发布策略 | 当前约定仍为 61 维观测、14 维动作；训练需要 CUDA，现成策略推理与训练分开 |
| **HAT 板工程已公开** | 查原理图、PCB、BOM 和生产文件，减少重复设计 | 不代表整机机械 CAD、IMU 桥固件或整机 BOM 都已公开 |

## 选一个马上能开始的方向

| 你现在有什么 | 先做什么 | 本项目入口 |
|---|---|---|
| 只有浏览器 | 在线运行现成策略，理解操作与动作 | [路线选择](../getting-started/choose-your-path.md) |
| 想写控制软件 | 用真实 daemon 接模拟机体，先查状态再发动作 | [控制栈仿真](../getting-started/simulation-first.md) |
| 想训练新动作 | 先运行现成模型，再做小规模训练检查 | [训练与导出](../simulation/reproducible-training-and-export.md) |
| 准备自己组装 | 先选舵机路线，完成单关节和总线验收 | [复刻实施指南](../hardware/replica-integration-guide.md) |
| 已有官方机器人 | 核对版本和健康状态，再看更新与控制工具 | [真机入口](../getting-started/official-robot-owner.md) |

## 开发者：真实控制栈仿真

在官方源码工作区准备 Rust 构建环境和匹配的 RL 虚拟环境，按官方仿真说明安装依赖后执行。以下是已核对的命令入口，本项目未作运行通过声明。

```bash
# 从 microduck 源码目录执行；将路径改成你的 RL 仓库
export DUCK_SIM_RL=/path/to/microduck_rl
scripts/duck-sim
scripts/duck-sim status
scripts/duck-sim ctl health
scripts/duck-sim realtime
scripts/duck-sim down
```

单机先通过，再考虑 `scripts/duck-sim boot 4`。多机容器需要 sudo、systemd-nspawn 和 mmdebstrap。模拟摄像头需额外依赖和算力；实时倍率不足会影响闭环控制，不能把慢速仿真中的失稳直接归因于策略。

旧文档中“daemon 仿真只在实验分支”的结论属于 2026-09-03 历史快照，已由本次主线核查取代。历史参数值仍保留其各自基线，不因更新首页就自动成为最新版参数。
