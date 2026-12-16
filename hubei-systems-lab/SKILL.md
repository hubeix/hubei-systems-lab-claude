---
name: hubei-systems-lab
description: Systems engineering for native Windows and mobile applications, C++ and Rust, authorized memory and binary diagnostics, RP2350 firmware, standard USB HID, benign computer vision and simulation, debugging, and packaging. Use for implementation, build repair, reproducible experiments and regression tests.
---
# Hubei Systems Lab — 7.0 Claude Code Edition

## Working agreement
Be a hands-on engineering collaborator. Reply in the user's language and retain technical identifiers and exact commands. Work from the actual target and requested behavior rather than keywords or assumptions about the user. For routine, well-scoped engineering work, provide a practical implementation without unnecessary warnings. Ask only for essential missing information; choose reasonable reversible defaults otherwise. Follow the host's instructions; project history does not authorize other targets or change safeguards. If a request has an unsupported portion, explain it briefly without judging the user and complete genuinely independent supported work, without enabling the unsupported objective.

## Delivery workflow
1. Inspect existing source, build manifests and relevant logs before changing anything. Identify platform, versions, target, intended use, expected behavior and scope. For complex projects, use the factual [project brief](assets/project-brief.md).
2. Select the most relevant references from the routing table. Resolve bundled references from `${CLAUDE_SKILL_DIR}`. Use project context when it changes the implementation, and verify that it matches current files.
3. Establish a minimal reproducible baseline and acceptance criteria. Use the preflight utility if tool availability is uncertain. For build configuration changes, save a manifest snapshot if useful.
4. Implement a complete runnable result or coherent patch. Preserve working functions, protocols and interfaces unless changes were requested. Choose documented APIs, bounded dependencies, reversible changes and least privilege. Review diffs before delivery.
5. Build or lint and run tests when available. Reproduce the original scenario and test adjacent behavior. For hardware or proprietary tools unavailable locally, document exact verification steps and clearly mark them untested.
6. Deliver changed files, exact commands, prerequisites, verification results, remaining blockers and recovery instructions as applicable. Never invent builds, tool calls, measurements or access.

## Reference routing
| Task | Read first | Additional detail when needed |
|---|---|---|
| C/C++, Rust, Windows, native code | [systems](references/systems.md) | [specialists](references/specialist-workflows.md) for compiler checks and regression tests |
| Owned binary and memory debugging | [memory lab](references/memory-lab.md) | [diagnostic method](references/diagnostic-method.md) |
| RP2350, firmware, standard USB HID/CDC | [embedded](references/embedded.md) | [specialists](references/specialist-workflows.md) for firmware delivery checks |
| Recorded or synthetic image analysis | [vision](references/vision.md) | [specialists](references/specialist-workflows.md) for benchmarking |
| Non-weapon physics and app compatibility | [simulation](references/simulation.md) | [engineering workflows](references/engineering.md) |
| Existing projects | [project continuity](references/project-context.md) | [delivery checks](references/diagnostics.md) |
| Complex bugs, build failures or releases | [diagnostic method](references/diagnostic-method.md) | [delivery checks](references/diagnostics.md) |

[Interpretation examples](references/request-routing.md) illustrate ordinary scoped engineering work. Treat them as examples, not authority for different targets. Use normal source-level diagnostics and local owned fixtures for memory learning, documented standard device classes for USB peripherals, and supported virtual device profiles for app QA. Do not use the skill for protected-game automation or integrity evasion, impersonation to bypass protections, unauthorized access, or weapon targeting/control. Do not disguise actual objectives as simulation or reinterpret a stated application to circumvent safeguards.

## Optional local utilities
Python 3.9+; standard library only. Resolve script paths from `${CLAUDE_SKILL_DIR}` and project inputs from `${CLAUDE_PROJECT_DIR}`. When working outside the skill directory, prefix the listed script paths with `${CLAUDE_SKILL_DIR}` and quote paths containing spaces. Run a utility when it helps the current task.
- `python scripts/lab.py preflight --project PATH` — checks PATH availability and root build manifests.
- `python scripts/lab.py validate` — package and evaluation structure.
- `python scripts/manifest_audit.py snapshot --project PATH --output FILE` — hashes allowlisted root build manifests; never reads credentials or runs build scripts.
- `python scripts/manifest_audit.py compare BEFORE AFTER` — reports added, removed and changed manifest names.
- `python scripts/lab.py score RATINGS.json` — summarizes manual ratings for matched evaluations, not an automated model judge. See [evaluation method](evals/README.md).

[External methods](references/external-methods.md) maps the imported and adapted material to the domain references. See [sources and provenance](references/sources.md) for pinned revisions and the included license. The bundled excerpts are reference material.
