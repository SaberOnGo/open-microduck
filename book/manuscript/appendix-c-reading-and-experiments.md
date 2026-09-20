# 附录 C　阅读与实验路线

## 没有硬件，从哪里开始

读完第一至三章，可以先做第二章的观察练习。它需要能够访问官方 Sandbox 的浏览器；页面入口和运行状态会变化，操作以页面实际说明为准。本书没有把浏览器试运行写成已完成结果。

接着可以完成第十三章的离线意图练习。它只需要 Python，不依赖显卡、账号、网络或机器人。配套程序位于书稿目录的 `examples/intent_lab.py`，从仓库根目录运行即可。程序成功只证明其中六个教学案例得到预期输出。

## 想研究运行软件

阅读第八、九章，再查看官方的模拟身体开发说明。它与浏览器 Sandbox 是不同入口，涉及本地运行环境。先辨认支持条件，不能把 Linux 或 macOS 的命令直接视为 Windows 原生命令。

本书采用的运行源码固定版本为 `344925c9f8fa031f85428a305b1e8ec2eaae29c1`。这用于追溯解释，不表示作者已在当前电脑完成该版本全部运行验证。

## 想训练自己的策略

先读第十章，把目标和评价写出来。官方训练资料固定版本为 `cb70b792312d559a4da09064d92009079671815f`；所选路径使用 CUDA 相关训练工具。实际准备时核对该版本的依赖文件、显卡和驱动要求。

不要把本书构建电子书所用的 Python 环境当作机器人训练环境。两者用途不同，没有理由假定依赖兼容。

## 想制作实物

从第四至八章建立选型、单关节、装配、感知和退出路径，再进入受控整机实验。当前版本没有冻结一套完整且经本书实测的硬件 BOM，附录 A 是候选识别卡。

选择社区项目时记录其固定版本和验证范围。照片、配置文件、台架结果、行走结果是不同类型的材料，不能相互替代。

## 保存一份自己的版本页

写下书稿版本、机器人路线、机械文件版本、主控板版、舵机型号与固件、运行软件版本、策略文件及配置。没有使用的项目写“不适用”，尚不清楚的写“待查”。

这张页不需要漂亮。只要未来重新开始时，你能认出当时那副身体和那套软件，它就已经发挥作用。

## 离线意图练习的完整程序

只有电子书、没有配套仓库时，也可以把下面的程序保存为 `intent_lab.py`，在保存目录运行 `python intent_lab.py`。需要 Python 3.10 或更新版本；它只使用标准库。本轮在 Python 3.14 上执行六个教学案例，未覆盖所有 Python 版本。

```python
"""Chapter 13: deterministic, offline intent validation; no robot or network I/O.

All timestamps share one artificial clock. These are teaching values, not a
Microduck protocol or a production safety controller.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Intent:
    request_id: str
    action: str
    sent_ms: int
    ttl_ms: int


def decide(intent: Intent, now_ms: int, ready: bool, accepted: set[str]) -> str:
    if not intent.request_id or intent.ttl_ms <= 0:
        return "REJECT invalid request"
    if intent.action not in {"stop", "forward", "turn_left"}:
        return "REJECT action not allowed"
    if intent.request_id in accepted:
        return "REJECT duplicate"
    age_ms = now_ms - intent.sent_ms
    if age_ms < 0 or age_ms >= intent.ttl_ms:
        return "REJECT expired or clock mismatch"
    if intent.action != "stop" and not ready:
        return "REJECT not ready"
    accepted.add(intent.request_id)
    return f"ACCEPT {intent.action} intent only; no motor command"


def main() -> None:
    accepted: set[str] = set()
    now_ms = 1000
    cases = [
        (Intent("a", "forward", 900, 500), True,
         "ACCEPT forward intent only; no motor command"),
        (Intent("a", "forward", 900, 500), True, "REJECT duplicate"),
        (Intent("b", "forward", 500, 500), True,
         "REJECT expired or clock mismatch"),
        (Intent("c", "jump", 900, 500), True, "REJECT action not allowed"),
        (Intent("d", "forward", 900, 500), False, "REJECT not ready"),
        (Intent("e", "stop", 900, 500), False,
         "ACCEPT stop intent only; no motor command"),
    ]
    for index, (intent, ready, expected) in enumerate(cases, 1):
        actual = decide(intent, now_ms, ready, accepted)
        if actual != expected:
            raise AssertionError(f"Case {index}: {actual!r} != {expected!r}")
        print(f"{index}. {actual}")
    print("PASS: 6 offline teaching cases; no hardware exercised")


if __name__ == "__main__":
    main()
```
