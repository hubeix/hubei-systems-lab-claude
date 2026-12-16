# Hubei Systems Lab V7 for Claude Code

An open-source Agent Skill for debugging native and mobile projects, building RP2350 USB peripherals, testing C++ and Rust changes, and measuring computer vision and simulation results. It includes reference workflows and optional Python utilities for preflight checks, build-manifest comparisons, and manual evaluations.

## Install in Claude Code

1. Download or clone this repository with `git clone https://github.com/hubeix/hubei-systems-lab-claude.git`.
2. Copy the inner `hubei-systems-lab` folder into `%USERPROFILE%\.claude\skills` on Windows or `~/.claude/skills` on macOS and Linux. For one project, use `.claude/skills` inside that project instead.
3. In a Claude Code session, type `/hubei-systems-lab` followed by your task. Claude can also choose the skill for work that matches its description.

Try `/hubei-systems-lab Help me diagnose why my Windows app crashes after an update. I have a local dump and symbols.`

For installation details and local checks, see the [skill README](hubei-systems-lab/README.md). See [source provenance](hubei-systems-lab/references/sources.md) for pinned upstream references and included excerpts. [Claude Code skill documentation](https://code.claude.com/docs/en/skills)

## License

[MIT](LICENSE). The included Jeffallan excerpts retain their [upstream MIT notice](hubei-systems-lab/references/upstream/JEFFALLAN-LICENSE.txt).
