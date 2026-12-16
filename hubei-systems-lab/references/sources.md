# Source provenance — V7

V7 extends the earlier engineering references, utilities, tests, evaluation cases and build-manifest audit. The upstream files below were fetched from the pinned revisions and inspected.

## Included upstream excerpts

The following Markdown sections are reproduced as reference examples under the included [Jeffallan MIT license](upstream/JEFFALLAN-LICENSE.txt). The [specialist workflow](specialist-workflows.md) describes how to use the examples with an existing project.

| Included file | Pinned source and section |
|---|---|
| [C++ sanitizer excerpt](upstream/jeffallan-cpp-sanitizers.md) | [Jeffallan C++ Pro build tooling](https://github.com/Jeffallan/claude-skills/blob/06f89ecb6b66044e720cc2d8c082546ee1c1e038/plugin/skills/cpp-pro/references/build-tooling.md#sanitizers), `Sanitizers` |
| [Rust testing excerpt](upstream/jeffallan-rust-integration-tests.md) | [Jeffallan Rust Engineer testing reference](https://github.com/Jeffallan/claude-skills/blob/06f89ecb6b66044e720cc2d8c082546ee1c1e038/plugin/skills/rust-engineer/references/testing.md#integration-tests), `Integration Tests` |

The original notice is from the [license at the same Jeffallan revision](https://github.com/Jeffallan/claude-skills/blob/06f89ecb6b66044e720cc2d8c082546ee1c1e038/LICENSE).

## Methods adapted in V7

| Source read at a pinned revision | Application in Hubei Systems Lab |
|---|---|
| [Microsoft WinDbg Diagnostic Method](https://github.com/microsoft/win-dev-skills/blob/a23a1df21bdd30967317cfcdab1f2874862ce3d0/plugins/windbg/skills/windbg-diagnostic-method/SKILL.md) | Check build, symbols, exception context and available wait evidence for local diagnosis. |
| [Jeffallan Debugging Wizard](https://github.com/Jeffallan/claude-skills/blob/06f89ecb6b66044e720cc2d8c082546ee1c1e038/plugin/skills/debugging-wizard/SKILL.md) | Reproduce and isolate a failure, then rerun the same scenario after changing the code. |
| [Jeffallan Embedded Systems](https://github.com/Jeffallan/claude-skills/blob/06f89ecb6b66044e720cc2d8c082546ee1c1e038/plugin/skills/embedded-systems/SKILL.md) | Confirm the RP2350 board profile and SDK, then progressively verify a standalone TinyUSB HID device. |
| [Jeffallan C++ Pro](https://github.com/Jeffallan/claude-skills/blob/06f89ecb6b66044e720cc2d8c082546ee1c1e038/plugin/skills/cpp-pro/SKILL.md) and [Rust Engineer](https://github.com/Jeffallan/claude-skills/blob/06f89ecb6b66044e720cc2d8c082546ee1c1e038/plugin/skills/rust-engineer/SKILL.md) | Select diagnostic checks and regression tests that fit the existing language and build. |
| [Alireza Senior Computer Vision](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/engineering-team/skills/senior-computer-vision/SKILL.md) | Define a verification sample and use it for a before/after comparison of tracking quality and latency. |
| [Anthropic Skill Creator](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/skill-creator/SKILL.md) | Use the previous installed version as the baseline for a matched skill evaluation. |

Domain references also link to relevant official tool documentation. Skill authoring and discovery conventions follow [OpenAI's skill guide](https://learn.chatgpt.com/docs/build-skills) and [Claude Code's skill guide](https://code.claude.com/docs/en/skills).
