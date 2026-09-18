# 上游版本基线

核查日期：2026-09-18。下表用于本轮功能核查，旧参数表继续使用其注明版本。

| 组件 | 分支 / 发布版本 | 核查版本 |
|---|---|---|
| 官方控制软件 | main | `344925c9f8fa031f85428a305b1e8ec2eaae29c1` |
| 最新 daemon 发布 | daemon-v0.14.1 (2026-09-17) | 已核对发布说明 |
| 官方训练与仿真 | develop | `cb70b792312d559a4da09064d92009079671815f` |
| Robot HAT | 默认分支快照 | `88d51faf7f5fcc845d2e3b42d4f05ebb98b963b9` |

`robotd --sim` 与 `scripts/duck-sim` 已在上述 main 中，不能再标成仅实验分支可用。本轮核查的是源码和官方说明，未进行新功能运行或真机验证。

## 历史参数快照

- 2026-09-03：runtime `2c61dcc1f03440541cdc0729f7a375b2a9ea3005`，RL `29e887ecfbf5d37144759e5a9f8a176dfb83d547`。
- 当时的 daemon 仿真分支快照为 `0cd676d6fbb6e90a762c84aa63abe7a02dbc9495`，仅供重现历史分析。
- 旧参数、模型物理属性和训练结果没有在本轮全部重新提取，不把新的代码 SHA 当作旧数值已复验的依据。

[最新进展与使用入口](latest-progress.md) · [来源与许可证](../legal/provenance-and-licenses.md)
