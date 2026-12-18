# 在隔离项目中试用

以下步骤供开发者验证，尚未实测所有客户端。技能本身均为文本。结构检查另需 Python 3.10 或以上。

1. 创建一个不含真实数据的测试项目，在项目根目录建 `.agents/skills/`。不要直接向个人技能库覆盖安装。
2. 在本仓库的 `skills/` 下选一个技能，将整个文件夹复制到测试项目的 `.agents/skills/` 下。若有同名目录，换用空白项目或先比对版本。
3. 确认文件路径为 `.agents/skills/huohuo-handoff/SKILL.md` 或 `.agents/skills/huohuo-prompt-refiner/SKILL.md`。参考资料应与入口一起保留。
4. 在 Codex 打开该测试项目。从技能选择器检查名称和来源。若未出现，重启客户端，再核对目录名和文件名。
5. 在新对话显式调用所选技能，例如 `$huohuo-prompt-refiner 帮我起草清单导出要求，先别执行`。随后在新会话不点名再试一次，分开记录结果。

卸载前核对位置、是否为链接及是否有本地改动。只移除本次复制到测试项目中的技能副本，保留仓库源码。

[Codex 技能文档](https://developers.openai.com/codex/skills.md) · [验证范围](compatibility.md)
