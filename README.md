# HuoHuo Skills

[English](README.en.md) · [安装与移除](docs/installation.md) · [示例](examples/03-interrupted-recovery/README.md) · [验证范围](docs/compatibility.md)

**把一句口头需求整理成指令，让下一位执行者看懂现场、接着做。**

开发预览 · 两个技能可分别阅读。当前只提供最小工作流程和合成示例，尚未完成行为验证或公开发布。许可证待定。

| 你手上有什么 | 选择 | 预期得到什么 |
| --- | --- | --- |
| 一句想法、一段含糊的要求 | [huohuo-prompt-refiner](skills/huohuo-prompt-refiner/SKILL.md) | 保留原意、约束和验收方式的指令草稿 |
| 已经开始的任务、过期进度或一份交接材料 | [huohuo-handoff](skills/huohuo-handoff/SKILL.md) | 已核实的进度、缺失的证据和下一步 |

## 试读一个中断案例

> 昨天导出清单时窗口断开了。先看一下还要不要重跑，不要改文件。

检查点写着“正在导出”。目录中却已经出现了结果文件。下一位执行者先核对任务编号、进程和内容，再判断哪一步仍未完成。

1. [只起草要求](examples/01-prompt-refinement/README.md)
2. [约定各自能做什么](examples/02-task-handoff/README.md)
3. [比对检查点和实际结果](examples/03-interrupted-recovery/README.md)
4. [把两项技能串起来](examples/04-combined-workflow/README.md)

## 参与开发

阅读 [设计约定](docs/design.md) 和 [测试说明](tests/evaluation.md)。提交案例前请看 [贡献指南](CONTRIBUTING.md) 与 [安全说明](SECURITY.md)。变更记录见 [CHANGELOG](CHANGELOG.md)。
