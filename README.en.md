# HuoHuo Skills

[简体中文](README.md)

Two independent, text-based skills for drafting instructions and resuming work across sessions. Development preview. Behavior testing and licensing are pending. The current skill instructions and examples are in Chinese.

| Skill | Use it when | Output |
| --- | --- | --- |
| [huohuo-prompt-refiner](skills/huohuo-prompt-refiner/SKILL.md) | A request needs clearer scope or acceptance criteria | A draft that preserves the user's limits |
| [huohuo-handoff](skills/huohuo-handoff/SKILL.md) | Another session stopped mid-task | Evidence, unresolved work and a safe next step |

For a local Codex trial, copy one complete skill folder into an isolated project's `.agents/skills/` directory. Check for an existing folder before copying. Open the project and explicitly select the skill. Neither skill needs the other.

In the [sample export](examples/03-interrupted-recovery/README.md), the checkpoint says “running” but a result already exists. Compare the job ID, exit state and file contents before recommending a retry. All example data is synthetic.

[Testing](tests/evaluation.md) · [Security](SECURITY.md) · [Contributing](CONTRIBUTING.md)
