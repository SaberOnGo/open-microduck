# 附录 E　参考资料与致谢

以下用作者、作品名和定位词列出资料，适用于电子书和纸书。正文中的编号与本表对应。精确网络地址和完整提交号保存在编辑台账，不要求读者靠链接理解正文或识别采购元件。

1. **Pollen Robotics**：Microduck 产品介绍。定位词：Pollen Robotics Microduck。资料核查日期：2026 年 9 月 20 日。用于确认项目归属及产品入口，不把宣传展示等同于本书实测。

2. **Pollen Robotics**：microduck 官方运行软件。重点文件：README、duck-control/src/model.rs、deploy/robotd.toml。固定版本：344925c9f8fa。用于关节映射、策略接口及控制周期配置。数字只代表所核对版本。

3. **Pollen Robotics**：microduck_rl 官方训练项目。重点文件：README。固定版本：cb70b792312d。用于训练与策略导出路径的背景说明；本书本轮未执行训练。

4. **fanhao375 及 microduck-replica 项目参与者**：Microduck 复刻，README、LICENSE、NOTICE，以及装配图和构建照片。固定版本：912a685684d9。社区重建和作者报告与本书实测分别看待。两幅采用图片的署名和用途见图题，原始声明随书稿素材保存。

5. **JoyandAI 及 OpenMicroDuck 项目参与者**：OpenMicroDuck，README、LICENSE、NOTICE。固定版本：21c5a19ec2a0。用于辨认社区路线与候选器件。不同文件的许可表述存在差异，不能用 README 的概括代替逐项素材核对。

6. **Pollen Robotics**：Microduck Sandbox，发布在 Hugging Face Spaces。定位词：pollen-robotics microduck-simulator。作为读者观察练习的入口，本轮未做交互实测。

7. **ROBOTIS**：DYNAMIXEL XL330-M288-T e-Manual。定位词：ROBOTIS e-Manual XL330-M288-T Specifications。核对工作电压等具体型号规格，资料核查日期：2026 年 9 月 20 日。

8. **Pollen Robotics**：microduck，duck-control/src/imu.rs。固定版本同资料 2。用于核对 IMU 解码链路，不将普通模块视为已实现相同协议的替代件。

9. **Pollen Robotics**：microduck，docs/design/architecture.md。固定版本同资料 2。用于运行软件职责及服务分工。

10. **Pollen Robotics**：microduck，docs/robot/simulation.md，题为 The simulated duck。固定版本同资料 2。用于说明实际运行服务连接模拟身体的路径及真实硬件驱动的验证边界。

11. **STMicroelectronics**：LSM6DSV16X Datasheet，DS13510，Rev 4，2023 年 5 月。用于惯性传感器包含加速度计、陀螺仪及数据接口的说明；芯片规格不能替代模块原理图。

12. **Pollen Robotics**：microduck_rl，scripts/export.py 及 README 的导出说明。固定版本同资料 3。用于策略导出与观测归一化的说明。

13. **Rhoban 及 BAM 项目贡献者**：BAM，Identify and simulate extended friction models for servo-actuators。资料核查日期：2026 年 9 月 20 日。用于指认执行器辨识工具，不声称本书完成辨识实验。

14. **MuJoCo 开发者**：MuJoCo Documentation，Overview。资料核查日期：2026 年 9 月 20 日。用于物理仿真及模型描述的背景。

感谢上述项目公开资料与过程，使独立学习者能够核对自己的理解。特别感谢 microduck-replica 项目参与者提供并按许可发布装配图与制作照片。采用资料不代表这些作者参与了本书审校，也不代表他们为书中教学假设背书。

本书不是上述机构或作者的官方出版物。图片署名表示作品来源，不表示作者对本书所有内容提供背书。
