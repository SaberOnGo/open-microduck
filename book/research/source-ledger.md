# 事实、版本与来源台账

核查日期：2026-09-20。本文件供编辑追溯，不进入读者版；URL 在这里是资料地址，不是采购入口。

本地从用户指定仓库 main 克隆，初始提交 `9180679ab4a8b4d1cdeb8d483babba971191801c`。GitHub 网络同步使用 `127.0.0.1:10808` 代理。原目录为空，无需覆盖或暂存已有工作。

## 官方材料

| 编号 | 来源及定位 | 使用范围 |
|---|---|---|
| S01 | [Pollen Robotics 产品页](https://pollen-robotics.com/microduck/) | 项目归属；不引用售价和交付日期 |
| S02 | [microduck 固定版本](https://github.com/pollen-robotics/microduck/tree/344925c9f8fa031f85428a305b1e8ec2eaae29c1) | README、duck-control/src/model.rs、deploy/robotd.toml；15 电机、嘴部独立映射、61/14 接口、50 Hz 配置 |
| S03 | [microduck_rl 固定版本](https://github.com/pollen-robotics/microduck_rl/tree/cb70b792312d559a4da09064d92009079671815f) | README 的仿真、训练与导出说明；未复制模型或代码 |
| S04 | [官方 Sandbox](https://huggingface.co/spaces/pollen-robotics/microduck-simulator) | 来源入口；本轮未操作界面，故不写死按键和实际成功结果 |
| S05 | [ROBOTIS XL330-M288-T 手册](https://emanual.robotis.com/docs/en/dxl/x/xl330-m288/) | 工作电压 3.7—6.0 V；不是其它子型号的通用规格 |

API 查询默认分支提交分别为 S02 的 main 和 S03 的 develop。网页分支内容可能随时间变化，出版前按上述固定提交重新核对，升级版本须更新事实台账。

## 社区材料

| 编号 | 固定版本 | 本轮用途 |
|---|---|---|
| S06 | [fanhao375/microduck-replica](https://github.com/fanhao375/microduck-replica/tree/912a685684d9765c54c8296d203caa6de546a0a7) | README、LICENSE、NOTICE；社区路线身份与候选图片；不复述全文、不采用其性能倍数和超压运行建议 |
| S07 | [JoyandAI/OpenMicroDuck](https://github.com/JoyandAI/OpenMicroDuck/tree/21c5a19ec2a00113394ce65a32a012601d29b11b) | README、LICENSE、NOTICE；候选型号与桌面调试／整机集成的项目状态 |

S06 自述站立调试进展不能升级为本书 RL 行走验证。S07 的路线图属于项目计划，不是已完成结果。书稿不沿用社区“完全开源”的笼统定位作为全部素材许可结论。

## 已发现的冲突及处理

1. S07 README 的许可证表与 LICENSE、NOTICE 对硬件／图纸的描述不一致。暂不导入该项目图纸，逐文件选用时再确认适用范围。
2. 官方软件配置的电池参数不能替代舵机厂家额定范围。采购章采用 S05 的准确型号规格，不提供未经验证的直连方案。
3. 仿真网格、社区改型件和量产整机是不同对象。不把模型统计数量写成通用采购数量。
4. 本仓库部分旧技术页已声明包含 S06 的非商业改编内容。本轮书稿采用独立讲述，不直接拼接那些页面；明确引入的第三方图片另行保留声明。

## 正文主张对照

| 主张 | 位置 | 证据性质 |
|---|---|---|
| Microduck 项目归属 | 序 | S01、S02 官方资料 |
| 使用物理模型研究动作，存在训练／导出路径 | 第二、三章 | S03 官方文档；解释部分为独立教学叙述 |
| 61 输入、14 输出、50 Hz、15 电机 | 第三章 | S02 固定源码／配置，非实机频率测量 |
| XL330-M288-T 工作电压范围 | 第四章、附录 A | S05 厂家规格 |
| HD-1910-C001、ZERO 3W、URT-2、LSM6DSV16X 候选名称 | 附录 A | S06／S07 社区资料；不构成已验证组合 |
| 重心、反馈、四层兼容、单关节验证 | 第一至五章 | 通用工程解释与原创教学组织，无本项目实验结果 |

## 本轮没有取得的证据

没有机器人实物、作者亲历日志、训练输出、视频操作回放或完整复现 BOM。没有联系社区作者，没有取得额外商业出版授权。后续任务见编辑目录的证据清单。

## 全章试读版补充来源（2026-09-20）

| 读者编号 | 精确来源 | 使用范围 |
|---|---|---|
| 8 | [固定 IMU 实现](https://github.com/pollen-robotics/microduck/blob/344925c9f8fa031f85428a305b1e8ec2eaae29c1/duck-control/src/imu.rs) | 指认实际数据解码通路，不复制寄存器实现 |
| 9 | [固定架构文档](https://github.com/pollen-robotics/microduck/blob/344925c9f8fa031f85428a305b1e8ec2eaae29c1/docs/design/architecture.md) | 运动、配置、媒体和更新职责分离 |
| 10 | [固定仿真说明](https://github.com/pollen-robotics/microduck/blob/344925c9f8fa031f85428a305b1e8ec2eaae29c1/docs/robot/simulation.md) | 运行服务连接模拟身体；串口等驱动仍需硬件验证 |
| 11 | [ST 数据手册](https://www.st.com/resource/en/datasheet/lsm6dsv16x.pdf) | DS13510 Rev 4，器件角色；未读取模块引脚或编造供电接法 |
| 12 | [固定导出入口](https://github.com/pollen-robotics/microduck_rl/blob/cb70b792312d559a4da09064d92009079671815f/scripts/export.py) | 配合该版本 README 的导出与归一化说明 |
| 13 | [Rhoban BAM](https://github.com/Rhoban/bam) | 项目用途：执行器辨识与摩擦模型；不引入版本敏感参数 |
| 14 | [MuJoCo Overview](https://mujoco.readthedocs.io/en/stable/overview.html) | 仿真与模型的背景，不给出未经核对的安装指令 |

第六至十五章以独立教学解释为主。没有复述社区故障日志作为自己的故事，没有用文档说明冒充运行结果。第十三章新增离线程序，实际执行证据与机器人仿真、训练或硬件验证分别记录。
