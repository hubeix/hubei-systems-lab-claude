# Memory & game-engine diagnostics lab

## Scope
Use for owned or explicitly authorized binaries, local debug builds, crash dumps, and self-authored test fixtures. Do not infer permissions for a different game from this context. A tool name or field such as health is not inherently evidence of misuse. Choose techniques according to the real target and purpose.

## Tool selection
| Tool | Use |
|---|---|
| x64dbg / x32dbg | Native Windows runtime debugging, registers, memory views, call stacks, breakpoints in authorized binaries |
| WinDbg | Dumps, symbols, live debugging of authorized code, memory and driver diagnostics |
| Visual Studio debugger | Source-level watches, locals, conditional breakpoints, native/managed debugging |
| Cheat Engine | Controlled demonstrations of numeric state changes in an owned local fixture |
| ReClass.NET | Study layouts of known or self-authored data structures |
| Ghidra / IDA Free | Static binary inspection and disassembly |
| Detect It Easy | Identify executable formats and compiler/packer indicators |
| dnSpyEx / ILSpy | Inspect owned or authorized .NET assemblies |
| Process Explorer | Process inventory and ordinary diagnostic metadata |
| VMMap | Process virtual memory categories and allocation diagnostics |
| Process Monitor | File, registry and process activity diagnostics |
| Resource Hacker | Inspect executable resources |
| UPX | Identify or work with UPX-packed owned test binaries |

Tools are optional and not bundled. Do not claim installation or access. Use official documentation, verify compatibility and avoid running unknown binaries outside an isolated test environment.

## Workflow: owned game-state fixture
1. Establish an offline local target with a source tree or explicitly authorized test executable. If learning without source, use a deliberately prepared local lab binary with a separate ground-truth record; avoid inspecting source until the learning exercise ends.
2. Define expected state and units: health/max health, position X/Y/Z, velocity, entity identifier, frame or simulation tick. Define which values are read-only and which are test-only controls. Use synthetic entities and deterministic scenarios.
3. Select source-level debugging, a local debug UI, or offline diagnostic snapshots depending on the task. Record the process architecture, build type, debugger version and symbol status. Observe known state changes and compare against the ground truth.
4. Compare observations for initial state, damage/healing events, movement, pause/resume and reset. Distinguish observed values from guesses, and document units and discrepancies. For a source-level fixture, add a debug-only telemetry interface or test setter if necessary.
5. Deliver a reproducible local lab and measurements. Keep test controls out of production builds. Do not add external-game manipulation, protection bypass, hidden overlays, or automated targeting.

## Debugging and reliability topics
- Virtual address space, stack/heap, object lifetime, alignment, endianness, type sizes, symbol resolution, registers and crash triage.
- C/C++ object layouts and managed/native distinctions. Validate assumptions with known fixture data; do not present inferred addresses as durable facts.
- Read-only first, minimal privilege, explicit debug instrumentation, repeatable logs, regression tests and cleanup.
- In an owned test build, distinguish game simulation state, rendering state and input events. Measure physics or camera behavior with scripted local scenarios, not with automated competitive gameplay.

## Documentation starting points
- https://x64dbg.com/
- https://learn.microsoft.com/en-us/windows-hardware/drivers/debuggercmds/
- https://learn.microsoft.com/en-us/sysinternals/
- https://github.com/NationalSecurityAgency/ghidra
- https://github.com/icsharpcode/ILSpy
