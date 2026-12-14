# xqc-mega-cook

> **High-entropy game-dev prompting for coding agents. Turn chaotic ideas into playable prototypes.**

An installable Agent Skill for fast, reference-driven game development and vibe coding. It helps coding agents preserve the user's full creative intent, translate rough descriptions into useful game-development language, build the fun core loop before polishing, expose live tuning controls, coordinate safe parallel work, and keep projects recoverable.

The skill is packaged for **Claude Code**, **OpenAI Codex**, and the wider Agent Skills ecosystem. Additional compatibility manifests are included for Cursor and Antigravity.

## What it does

- **Rage-prompt translation:** preserve unusual details while turning a stream-of-consciousness idea into an actionable implementation plan.
- **Reference-first development:** use screenshots, videos, links, and working examples to ground visual and mechanical decisions.
- **Fun-first prototyping:** get a playable core loop running before spending hours on polish.
- **Live tuning:** add an in-game F5 debug/DJ panel for adjustable gameplay parameters when building games or simulations with movement.
- **Safe swarming:** parallelize independent work while keeping tightly coupled files under one orchestrator.
- **Recovery by default:** checkpoint risky changes with Git and maintain `BIBLE.md` and `HANDOVER.md` project notes.

## Install

### Claude Code

Add the marketplace and install the plugin:

```bash
claude plugin marketplace add kevindechang/xqc-cook-mode
claude plugin install xqc-mega-cook@xqc-mega-cook
```

Or from an interactive Claude Code session:

```text
/plugin marketplace add kevindechang/xqc-cook-mode
/plugin install xqc-mega-cook@xqc-mega-cook
```

### OpenAI Codex

Add the marketplace and install the plugin:

```bash
codex plugin marketplace add kevindechang/xqc-cook-mode
codex plugin add xqc-mega-cook@xqc-mega-cook
```

You can also install from Codex's Plugins Directory after adding the marketplace, or use the universal Agent Skills installer below.

### Universal Agent Skills installer

Install the skill into a supported agent:

```bash
npx skills add kevindechang/xqc-cook-mode --skill xqc-mega-cook
```

The Skills CLI supports many coding agents and can target specific agents with `--agent` / `-a`. See the [Skills CLI documentation](https://github.com/vercel-labs/skills/blob/main/docs/commands.md).

### Cursor

Install through Cursor's plugin flow using `.cursor-plugin/plugin.json`, or use the universal Skills CLI above.

### Google Antigravity

Install via the Antigravity CLI:

```bash
agy plugin install https://github.com/kevindechang/xqc-cook-mode
```

See [`.antigravity-plugin/INSTALL.md`](.antigravity-plugin/INSTALL.md) for local validation and manual clone instructions.

## Repository layout

```text
.
├── .agents/plugins/marketplace.json
├── .antigravity-plugin/
├── .claude-plugin/
├── .codex-plugin/plugin.json
├── .cursor-plugin/
├── .github/workflows/validate.yml
├── commands/megacook.md
├── evals/evals.json
├── rules/xqc-mega-cook.mdc
└── skills/xqc-mega-cook/
    ├── SKILL.md
    ├── references/
    └── scripts/validate_skill.py
```

## Validate locally

```bash
python3 skills/xqc-mega-cook/scripts/validate_skill.py
```

GitHub Actions runs the same offline validator on pushes and pull requests.

## Attribution and disclaimer

This is an independent, fan-made community skill inspired by public game-development and vibe-coding discussions. It is not affiliated with, endorsed by, or an official product of xQc, Anthropic, OpenAI, Google, Cursor, or the individuals mentioned in the skill materials. Names and references are used for context and attribution, not to imply sponsorship.

## License

MIT — see [`LICENSE`](LICENSE).
