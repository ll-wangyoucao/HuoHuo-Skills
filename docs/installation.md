# 在隔离项目中安装与移除

两个技能都是文本。任选其一，也可把两个目录并排放置。仅在运行仓库结构检查时需要 Python 3.10 或以上版本。

## 找到要复制的目录

| v0.1.0 压缩包 | 解压后要用的内容 |
| --- | --- |
| `HuoHuo-Skills-v0.1.0.zip` | 进入 `HuoHuo-Skills/skills/`，取所需的完整技能目录 |
| `huohuo-handoff-v0.1.0.zip` | 取 `huohuo-handoff/` |
| `huohuo-prompt-refiner-v0.1.0.zip` | 取 `huohuo-prompt-refiner/` |

单技能包只含技能所需的资源和许可。完整的合成练习和仓库测试在总包里。

## 验证安装位置

在不含私人资料的测试项目中建立 `.agents/skills/`。只复制选定目录，避免带入另一层版本号文件夹。若已有同名技能，先换到空白项目。同时安装两项时，请核对以下两个入口。

```text
.agents/skills/huohuo-handoff/SKILL.md
.agents/skills/huohuo-prompt-refiner/SKILL.md
```

保留各自的 `assets/`、`references/` 和 `LICENSE`。在 Codex 中打开测试项目，在新会话输入 `$`，核对名称和来源。若未显示，检查项目根目录、文件名、同名技能或禁用设置，再重启客户端。

从[快速开始](../README.md)选对应示例。若要检查自动选择，另开新会话，只输入示例里的自然语言，单独记录结果。名称可见只证明客户端发现了技能。

## 移除

核对目录是否为此次复制的副本、有无本地改动、是否为链接。保留需要的修改。仅移除测试项目内本次复制的技能目录，保留原仓库和其他技能。若为链接，先确认目标，切勿沿链接删除正本。重新打开项目检查该来源是否消失。

[Codex 技能文档](https://developers.openai.com/codex/skills/) · [验证范围](compatibility.md)
