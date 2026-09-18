# 来源与许可证

核查日期：2026-09-18。OpenMicroDuck 是独立研究项目，不代表原厂或下列作者；商标归各自权利人。

## 本次吸收资料

| 编号 | 来源、作者与固定版本 | 使用范围与许可 |
|---|---|---|
| C01 | [fanhao375 / microduck-replica](https://github.com/fanhao375/microduck-replica/tree/3599731c250a06648e18ca9fb1453b8a88410769)；作者及参与者见该版本 NOTICE | 装配/BOM 推导、HD-1910 适配、训练前数据和调试经验；文档及几何衍生内容为 CC BY-NC-SA 4.0，脚本为 Apache-2.0，具体文件以 LICENSE/NOTICE 为准 |
| H01 | [Pollen Robotics / RPI Robot HAT](https://github.com/pollen-robotics/elec_RPI_Robot_HAT/tree/88d51faf7f5fcc845d2e3b42d4f05ebb98b963b9) | 已核查 KiCad 工程、production 文件清单和 Apache-2.0 LICENSE；未导入工程文件 |
| O01 | [Pollen Robotics / microduck](https://github.com/pollen-robotics/microduck) | 官方软件与协议参考；Apache-2.0；各技术页保留其源码基线 |
| O02 | [Pollen Robotics / microduck_rl](https://github.com/pollen-robotics/microduck_rl) | 官方仿真与策略参考；代码 Apache-2.0，模型另有 README 中的 CC BY-SA-NC 声明，不能用代码许可覆盖模型 |

C01 核查文件：`LICENSE`、`NOTICE.md`、`README.md`、`software/README.md`、`docs/HD-1910训练前数据清单.md`、`docs/硬件入门.md`、`调试记录.md`。本次改动：重新组织为实施与验收表，删去采购宣传与未经本项目验证的性能承诺，保留第三方报告/待实测标签；未复制代码、CAD、照片、PCB 或软件安装包。

以下页面包含 C01 资料的改写整理，其相关改编内容按 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) 提供：中英文 `hardware/replica-integration-guide.md`、`hardware/community-bom-reconstruction.md` 中的社区重建部分。作者署名见 C01；OpenMicroDuck 负责本次整理。此许可要求署名、非商业使用和相同方式共享，不授予商标权，也不改变其它文件的许可。

## 官方进展核查记录

- [daemon-v0.14.1 发布说明](https://github.com/pollen-robotics/microduck/releases/tag/daemon-v0.14.1)：2026-09-17 发布；手机起立/启动策略、手柄重连与 App 文档。
- [主线仿真说明](https://github.com/pollen-robotics/microduck/blob/344925c9f8fa031f85428a305b1e8ec2eaae29c1/docs/robot/simulation.md)：单机、多机容器、模拟传感器及硬件验证边界；同版本 `robotd/src/main.rs` 已核对 `sim` 参数与 RemoteIo。
- [手机 App 设计](https://github.com/pollen-robotics/microduck/blob/344925c9f8fa031f85428a305b1e8ec2eaae29c1/docs/design/mobile-app.md)：built 状态、BLE/WebRTC 分工；[电脑端控制工具](https://github.com/pollen-robotics/microduck/blob/344925c9f8fa031f85428a305b1e8ec2eaae29c1/docs/robot/duckctl.md)。
- [RL 基线](https://github.com/pollen-robotics/microduck_rl/tree/cb70b792312d559a4da09064d92009079671815f)：核对 README、任务文件清单与 pyproject.toml；Python 3.12、61/14 契约与发布链路。未声称训练或真机复验通过。

## 历史社区资料索引

以下为既有文档中集中迁入的来源；除 C01 外，本轮未重新验证其当前状态或许可，不作为兼容性背书。

| 编号 | 来源 |
|---|---|
| C02 | [APX103/mjx_microduck](https://github.com/APX103/mjx_microduck) |
| C03 | [AlexandreEDMOND/microduck-rl-lab](https://github.com/AlexandreEDMOND/microduck-rl-lab) |
| C04 | [AmanPriyanshu/toodoom-the-mlx-metal-microduck](https://github.com/AmanPriyanshu/toodoom-the-mlx-metal-microduck) |
| C05 | [Arvmor/microduck-simulator](https://github.com/Arvmor/microduck-simulator) |
| C06 | [DollhouseRobotics/microduck-miniverse](https://github.com/DollhouseRobotics/microduck-miniverse) |
| C07 | [IronSpiderMan/MicroDuckModels](https://github.com/IronSpiderMan/MicroDuckModels) |
| C08 | [Liyucheng1997/318_lab-microduck-simulator](https://github.com/Liyucheng1997/318_lab-microduck-simulator) |
| C09 | [Lulzx/microduck-backflip](https://github.com/Lulzx/microduck-backflip) |
| C10 | [Macmachi/microduck-rl-genesis](https://github.com/Macmachi/microduck-rl-genesis) |
| C11 | [SAMBAS123/microduck-sandbox](https://github.com/SAMBAS123/microduck-sandbox) |
| C12 | [ThousandsOfTies/GarTalkableDuck](https://github.com/ThousandsOfTies/GarTalkableDuck) |
| C13 | [TommyZihao/microduck_runtime](https://github.com/TommyZihao/microduck_runtime) |
| C14 | [XWT985/microduck_robot](https://github.com/XWT985/microduck_robot) |
| C15 | [Xuexue-Jiang/microduck-rl](https://github.com/Xuexue-Jiang/microduck-rl) |
| C16 | [agentculture/microduck-cli](https://github.com/agentculture/microduck-cli) |
| C17 | [aj-dev-smith/microduck-mcp](https://github.com/aj-dev-smith/microduck-mcp) |
| C18 | [apirrone/microduck_app](https://github.com/apirrone/microduck_app) |
| C19 | [apirrone/microduck_kinematics_rs](https://github.com/apirrone/microduck_kinematics_rs) |
| C20 | [apirrone/microduck_maploc_rs](https://github.com/apirrone/microduck_maploc_rs) |
| C21 | [apirrone/microduck_pet_detect](https://github.com/apirrone/microduck_pet_detect) |
| C22 | [apirrone/microduck_sounds](https://github.com/apirrone/microduck_sounds) |
| C23 | [bentedesco/microduck-parkour](https://github.com/bentedesco/microduck-parkour) |
| C24 | [bihaokun/microduck-step-up-policy](https://github.com/bihaokun/microduck-step-up-policy) |
| C25 | [boris721/microduck-3d](https://github.com/boris721/microduck-3d) |
| C26 | [craigm26/duckkit](https://github.com/craigm26/duckkit) |
| C27 | [joeynyc/awesome-microduck](https://github.com/joeynyc/awesome-microduck) |
| C28 | [joeynyc/microduck-mcp](https://github.com/joeynyc/microduck-mcp) |
| C29 | [jonathanhawkins/microduck-lab](https://github.com/jonathanhawkins/microduck-lab) |
| C30 | [jvpflum/microduck-lab](https://github.com/jvpflum/microduck-lab) |
| C31 | [jvpflum/microduck-simulator](https://github.com/jvpflum/microduck-simulator) |
| C32 | [kabilankb/isaaclab-microduck](https://github.com/kabilankb/isaaclab-microduck) |
| C33 | [kgediya/specs-microduck](https://github.com/kgediya/specs-microduck) |
| C34 | [lgtkgtv/microduck_sim](https://github.com/lgtkgtv/microduck_sim) |
| C35 | [littlejohntj/microduck-sim](https://github.com/littlejohntj/microduck-sim) |
| C36 | [nickoenig37/mjlab_microduck_waddle](https://github.com/nickoenig37/mjlab_microduck_waddle) |
| C37 | [ob1-s/awesome-microduck](https://github.com/ob1-s/awesome-microduck) |
| C38 | [ob1-s/uduck-registry](https://github.com/ob1-s/uduck-registry) |
| C39 | [pezzonovante7/microduck-sidekick-dance](https://github.com/pezzonovante7/microduck-sidekick-dance) |
| C40 | [poboll/microduck-replica](https://github.com/poboll/microduck-replica) |
| C41 | [rokbenko/quackd](https://github.com/rokbenko/quackd) |
| C42 | [selinayfilizp/microduck-courier](https://github.com/selinayfilizp/microduck-courier) |
| C43 | [x10zyn/microduck-sim-playground](https://github.com/x10zyn/microduck-sim-playground) |

## 复用规则

OpenMicroDuck 尚未选择仓库统一许可证。第三方内容继续适用各自许可；公开可读不代表可以任意复制。复制或分发前保留文件要求的版权、LICENSE 和 NOTICE。来源页集中署名不能替代必须随文件分发的声明。

完整量产机械设计、整机 BOM 与未公开固件不因软件开源而获得许可。HAT 工程公开也不意味着整机全部开源。技术页使用证据类型和本页编号追溯社区资料；可执行命令、官方 API 与工具使用入口保留必要地址。
