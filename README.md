# Develop Skills

A collection of reusable, lightweight Agent Skills for software engineering.

面向日常软件工程的开源 Agent Skills 集合，按独立目录维护，可按需安装，无需一次加载全部技能。

## Skill catalog / 技能列表

| Skill | Purpose | Version |
| --- | --- | --- |
| [deslop-pro](skills/deslop-pro/SKILL.md) | Remove redundant AI comments and accidental complexity; preserve behavior, including embedded C/C++ constraints. / 清理 AI 冗余注释和过度设计，保护原有行为。 | 1.0.0 |

## Install / 安装

For agents supported by the Skills CLI:

```sh
npx skills add smallfishworld/develop_skill --skill deslop-pro -g
```

Alternatively, clone this repository and copy only `skills/deslop-pro/` into your agent's skill directory:

| Agent | Global skill directory |
| --- | --- |
| Claude Code | `~/.claude/skills/` |
| Codex | `~/.agents/skills/` |
| Pi | `~/.pi/agent/skills/` |

Restart or reload your agent if needed. Paths and CLI support can vary by client version; consult the client documentation. The skill requires no additional runtime dependencies.

## Usage / 使用

Ask your agent: `Use deslop-pro to clean up the current changes; preserve behavior and run relevant tests.`

中文示例：`使用 deslop-pro 清理本次 Git/SVN 变更的冗余注释和过度设计，保留必要技术注释，不改变业务行为。`

For automatic invocation, add to your project's AGENTS.md or CLAUDE.md: `After implementing changes, invoke deslop-pro if available; limit cleanup to the current task and preserve behavior.`

## Repository layout / 仓库结构

```text
skills/<name>/SKILL.md              # Portable skill entrypoint
skills/<name>/agents/openai.yaml    # Optional client UI metadata
skills/<name>/references/          # Load only as needed
scripts/validate_skills.py          # Repository-wide structural checks
tests/<name>/                       # Manual evaluation scenarios
.github/workflows/validate.yml      # Validation on push and PR
```

Each skill is independently installable; add new ones under `skills/` and update the catalog. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE). Deslop Pro is an independent, original implementation inspired by the general deslop approach, not an official Cursor product.
