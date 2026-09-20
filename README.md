# OpenMicroDuck

**简体中文（默认）** | [English](README.en.md)

**从浏览器里的第一步，到桌面上的双足机器人。**

Microduck 中文学习与复刻指南：在线体验、软件控制、强化学习、机械装配和电控调试。

在这里，你可以找到按步骤整理的入门路线、参数表和复刻检查清单，也能跟进官方软件的新能力。

**[开始体验](docs/zh-CN/getting-started/choose-your-path.md) · [最新进展](docs/zh-CN/upstream/latest-progress.md) · [动手复刻](docs/zh-CN/hardware/replica-integration-guide.md) · [文档目录](docs/zh-CN/README.md)**

## 最新进展 · 2026-09-18

| 值得尝试 | 有什么变化 |
|---|---|
| 手机控制 | 官方已发布 daemon-v0.14.1，补齐手机起立与策略启动入口，修复手柄重连问题 |
| 没有真机也能开发 | 真实控制软件接 MuJoCo 已进入官方主线，可继续探索多机仿真和模拟摄像头 |
| 自己组装一只 | 新增舵机路线对比、HAT 电控边界、分阶段验收和训练前数据清单 |

功能状态、环境要求和验证范围见[进展详情](docs/zh-CN/upstream/latest-progress.md)。

## 30 秒在线体验：不用安装

打开 [Pollen Robotics 官方 Microduck Sandbox](https://huggingface.co/spaces/pollen-robotics/microduck-simulator)，用方向键或 `WASD` 控制虚拟 Microduck，按 `Space` 重置。

这是运行官方已经训练好的 Policy：不需要 Python、CUDA 或实体硬件，也不等于重新训练模型。完全不懂这些词也没关系，先看[小白术语表](docs/zh-CN/getting-started/glossary.md)。

## 20 秒看懂 Microduck

```text
Camera ──► 视觉 AI ──────────────┐
ToF ────► 障碍物几何算法 ────────┼──► 高层行为判断
其它传感器 ───────────────────────┘      “走 / 看 / 踢”
                                           │
                                           ▼
                                        运动 RL
                                  61 个输入 → 14 个动作
                                           │
                                           ▼
                                     安全 + 电机控制
                                           │
                                           ▼
                                        15 个电机
```

标准 Walking Policy **不会直接读取 Camera 图像或原始 8×8 ToF 深度图**。视觉、ToF、高层行为、运动 AI 和电机控制是分开的几层。

## 第一次看，先选自己的路线

| 你想做什么 | 难度 | 先看这一页 |
|---|---:|---|
| 在线看看它怎么动 | 0 | [官方在线 Sandbox](https://huggingface.co/spaces/pollen-robotics/microduck-simulator) |
| 看懂机器人和强化学习 | 1 | [小白术语表](docs/zh-CN/getting-started/glossary.md) |
| 在本地运行现成 Policy | 2 | [第一步先做仿真](docs/zh-CN/getting-started/simulation-first.md) |
| 在仿真中研究 Microduck 兼容硬件变体 | 3 | [硬件变体仿真](docs/zh-CN/simulation/hardware-variant-simulation.md) |
| 训练或修改一个动作 | 3 | [训练与 ONNX 导出](docs/zh-CN/simulation/reproducible-training-and-export.md) |
| 使用购买的官方真机 | 2 | [官方真机用户入口](docs/zh-CN/getting-started/official-robot-owner.md) |
| 制作公开研究样机 | 5 | [公开复现路线图](docs/zh-CN/getting-started/public-reproduction-roadmap.md) |

不确定电脑、GPU、账号或费用要求时，先看[路线与电脑要求](docs/zh-CN/getting-started/choose-your-path.md)；遇到错误看[新手排错](docs/zh-CN/getting-started/troubleshooting.md)。

## 先记住 4 个数字

| 数字 | 含义 |
|---:|---|
| **15** | 当前 Runtime 中的物理电机 ID 数量 |
| **14** | 运动 Policy 控制的关节数量 |
| **61** | 标准运动 Policy 输入宽度 |
| **50 Hz** | 运动控制频率 |

## 文档入口

### 书稿

[《让小鸭子迈出第一步》](book/README.md)：已形成序、十五章及六个附录的全章试读初稿，提供 EPUB 和 HTML。采购内容使用关键词与规格，不依赖购物链接；当前为非商业研究初稿，尚非经过整机实测的出版定稿。

### 硬件

- [复刻实施指南：选型、装配、电控与验收](docs/zh-CN/hardware/replica-integration-guide.md)

- [硬件参数总表](docs/zh-CN/hardware/parameter-reference.md)
- [结构与装配地图](docs/zh-CN/hardware/structure-and-assembly-map.md)
- [公开硬件清单与 BOM 状态](docs/zh-CN/hardware/public-bom.md)
- [电控、总线、传感器与电源](docs/zh-CN/hardware/electronics-and-buses.md)
- [社区 BOM 重建](docs/zh-CN/hardware/community-bom-reconstruction.md)

### 软件

- [Microduck 软件架构：一眼看懂](docs/zh-CN/software/runtime-architecture.md)
- [控制循环：Microduck 到底怎么动起来](docs/zh-CN/software/control-loop-and-sensor-dataflow.md)
- [Autonomous Brain：高层行为怎么决定](docs/zh-CN/software/autonomous-brain.md)
- [运动学与里程计](docs/zh-CN/software/kinematics-and-odometry.md)
- [`robotd` 硬件协议](docs/zh-CN/software/robotd-hardware-protocol.md)
- [硬件 Bring-up 与标定](docs/zh-CN/getting-started/hardware-bringup-and-calibration.md)

### 仿真与训练

- [路线、电脑、GPU 与费用要求](docs/zh-CN/getting-started/choose-your-path.md)
- [小白术语表](docs/zh-CN/getting-started/glossary.md)
- [新手排错](docs/zh-CN/getting-started/troubleshooting.md)
- [仿真与强化学习](docs/zh-CN/simulation/model-and-rl.md)
- [硬件变体仿真](docs/zh-CN/simulation/hardware-variant-simulation.md)
- [技能、Policy 与运行时切换](docs/zh-CN/simulation/policy-catalog-and-switching.md)
- [可复现训练与 ONNX 导出](docs/zh-CN/simulation/reproducible-training-and-export.md)
- [Sim-to-real 参数总表](docs/zh-CN/simulation/sim-to-real-parameter-reference.md)

### 工具

- [上游参数 Diff 工具](tools/upstream-diff/README.md)

### 来源与研究状态

- [官方规格基线](docs/zh-CN/product/official-specifications.md)
- [待确认问题与来源冲突](docs/zh-CN/research/open-questions-and-conflicts.md)
- [上游版本基线](docs/zh-CN/upstream/version-matrix.md)
- [资料来源与证据地图](docs/zh-CN/sources.md)
- [完整中文文档索引](docs/zh-CN/README.md)

## 证据标签

OpenMicroDuck 会区分：

- **官方产品规格**：公开的产品级事实；
- **官方源码**：官方代码或文档中可直接验证；
- **官方仿真模型**：来自公开 Simulation Asset；
- **社区重建**：第三方根据公开资料推导；
- **Measured / 实测**：可复现的真实硬件测量；
- **Unresolved / 待确认**：公开证据不足。

没有证据的地方继续写“未知”，不靠猜测补齐。

## 仅公开资料原则

不得提交保密、泄露、私有或其它未公开工程信息。第三方资产必须具备可兼容的权利和来源说明。

详见：[研究规范](docs/zh-CN/research-guidelines.md)、[贡献指南](CONTRIBUTING.zh-CN.md)、[来源与许可证](docs/zh-CN/legal/provenance-and-licenses.md)。

## 项目边界

OpenMicroDuck 是独立、非官方的研究与资料项目。官方功能、社区报告、模型推导与本项目实测分别标注；复刻指南不等于整机已经通过验证。第三方署名与许可集中见[来源与许可证](docs/zh-CN/legal/provenance-and-licenses.md)。
