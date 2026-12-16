# Hubei Systems Lab V7 for Claude Code

تضم مراجع الأنظمة والذاكرة والمتحكمات، وأدوات الفحص والتقييم وتدقيق ملفات البناء. تتضمن خطوات مستفادة من مراجع GitHub للتشخيص وUSB HID والرؤية الحاسوبية وتطوير C++ وRust، ومقتطفين من مراجع Jeffallan مع رخصتهما. [المصادر والإصدارات المستخدمة](references/sources.md)

## Install and use in Claude Code

Copy `hubei-systems-lab` so `SKILL.md` sits directly inside it at one of these locations.

- All local projects on Windows — `%USERPROFILE%\.claude\skills\hubei-systems-lab`.
- All local projects on macOS or Linux — `~/.claude/skills/hubei-systems-lab`.
- One project — `<project>/.claude/skills/hubei-systems-lab`.

Run `/hubei-systems-lab` followed by a task in Claude Code. The skill uses the directory Claude Code supplies for its supporting files and the current project directory for project inputs. [Claude Code skill documentation](https://code.claude.com/docs/en/skills)

## Local validation (optional, from skill folder)
```powershell
python scripts/lab.py validate
python -m unittest discover -s tests -v
python scripts/lab.py preflight --project .
```
Python 3.9+ is only required for the optional scripts. No external packages or administrators required. The snapshot command requires a new JSON path and never overwrites it. Tool preflight checks PATH presence, not actual version or functionality. Snapshot reports root build manifests only, not a complete project backup.

For a behavior comparison, use the [manual evaluation method](evals/README.md) with V6 as the baseline. Package validation covers the files and local utilities. Model responses and hardware behavior require separate runs.
