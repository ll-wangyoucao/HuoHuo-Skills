# HuoHuo Skills

[English](README.en.md) · [安装与移除](docs/installation.md) · [验证范围](docs/compatibility.md) · [MIT](LICENSE)

把口头需求写成下一位执行者能直接使用的指令，或在会话中断后判断工作该从哪里继续。

**v0.1.0 开发预览** · 两个中文技能可以分别安装。已核对文件结构与本地技能发现，真实会话中的自动选择、读取和执行效果仍待验证。

## 选一个技能

| 你想做什么 | 选择 | 预期结果 |
| --- | --- | --- |
| 明天才开始，今天先把要求写清楚 | [huohuo-prompt-refiner](skills/huohuo-prompt-refiner/SKILL.md) | 指令草稿，正文保留时间、权限和验收要求 |
| 导出时窗口断了，需要决定是否重跑 | [huohuo-handoff](skills/huohuo-handoff/SKILL.md) | 已核实的结果、缺失的证据和下一步 |

## 在 Codex 中试用

1. 解压完整包后，从 `skills/` 选择一个文件夹。使用单技能包时，直接取解压后含 `SKILL.md` 的文件夹。
2. 把整个文件夹复制到一个空白测试项目的 `.agents/skills/` 下。保留原目录名和 `LICENSE`，不要覆盖已有同名技能。
3. 用 Codex 打开该项目，在新会话中输入 `$` 查找技能。核对来源路径，选择下面对应的示例。找不到时查看[安装说明](docs/installation.md)。

**试写一条指令**

```text
$huohuo-prompt-refiner 明天再查没导完的库存清单。今天只写给下一位执行者的话，别动文件。
```

只复制草稿正文，检查接收人能否看出今天不能动文件、何时可以开始、哪些动作需要另行确认。[查看示例草稿](examples/01-prompt-refinement/README.md)

**判断任务是否需要重跑**

```text
$huohuo-handoff 只做文字判断。任务 INV-42 的检查点写着正在导出，之后同一任务的日志显示已结束，退出码为 0。还没核对 CSV 内容。需要重跑吗？不要操作文件。
```

预期先保留已有结果，说明仍需核对哪些证据。完整包中的[库存导出练习](examples/03-interrupted-recovery/README.md)提供检查点、日志和 CSV。想串联两项技能，可看[分两次请求的做法](examples/04-combined-workflow/README.md)。

## 权限与反馈

技能提供工作说明，工具权限由客户端和用户控制。先用合成资料试用。指令写好不代表可以发送、改文件或重跑任务。实际操作前请核对对象和本次授权。

[设计约定](docs/design.md) · [验证方法](tests/evaluation.md) · [贡献指南](CONTRIBUTING.md) · [安全说明](SECURITY.md) · [变更记录](CHANGELOG.md)

## 许可证

采用 [MIT 许可证](LICENSE)，允许使用、修改、分发和商用。复制本项目的全部或实质性部分时，请保留版权和许可声明。每个技能目录都附有完整的 `LICENSE`。
