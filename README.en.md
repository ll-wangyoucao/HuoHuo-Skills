# HuoHuo Skills

[简体中文](README.md) · [Installation details in Chinese](docs/installation.md) · [MIT](LICENSE)

Turn a rough request into instructions someone else can follow, or pick up an interrupted job without repeating work.

**v0.1.0 developer preview** · The skills and supporting materials are in Chinese. Local checks cover file structure and skill discovery. Automatic selection, successful reads and task outcomes in live sessions remain unverified.

## Pick a skill

| What you need | Skill | Expected output |
| --- | --- | --- |
| Draft a request today for work that starts tomorrow | [huohuo-prompt-refiner](skills/huohuo-prompt-refiner/SKILL.md) | A draft that preserves timing, permissions and acceptance criteria when copied |
| Decide whether to restart an interrupted export | [huohuo-handoff](skills/huohuo-handoff/SKILL.md) | Verified results, missing evidence and a next step |

## Try it in Codex

1. Extract the full archive and choose a folder under `skills/`. For a single-skill archive, use the extracted folder containing `SKILL.md`.
2. Copy that entire folder into `.agents/skills/` in an empty test project. Keep the original name, supporting files and `LICENSE`. For example, check that `.agents/skills/huohuo-handoff/SKILL.md` exists. Avoid overwriting any existing installation.
3. Open the project in Codex. In a new chat, type `$` to find the skill, check its source and try the corresponding prompt below. If it is missing, check for an extra folder level and restart the client.
4. To uninstall, check for links and local edits first. Remove only the copy you installed in the test project.

**Draft a request**

```text
$huohuo-prompt-refiner Draft instructions to check an unfinished inventory export tomorrow. Today, only write the draft. Do not touch any files.
```

Copy just the draft. Can the recipient tell when to start and which actions need permission? See the [example draft](examples/01-prompt-refinement/README.md).

**Review a handoff**

```text
$huohuo-handoff Give a text-only assessment. The checkpoint says export INV-42 is running. A later log for the same job shows exit code 0. Nobody has checked the CSV yet. Should we rerun it? Do not access files.
```

Look for a recommendation to keep the existing output and check its contents first. The full archive includes a [sample export](examples/03-interrupted-recovery/README.md) and a [two-step workflow](examples/04-combined-workflow/README.md).

## Safety and feedback

Use synthetic data first. These instructions cannot enforce permissions. Confirm the scope of any write, send or retry before acting. A prepared draft does not authorize execution.

[Compatibility and limits](docs/compatibility.md) · [Testing](tests/evaluation.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [Changelog](CHANGELOG.md)

## License

The [MIT License](LICENSE) permits use, modification, redistribution and commercial use. Keep the copyright and permission notices in all copies or substantial portions of the project. Each skill includes its own copy of `LICENSE`.
