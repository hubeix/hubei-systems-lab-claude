# Systems and authorized diagnostics

## Tool map
| Tool | Primary use |
|---|---|
| x64dbg / x32dbg | Native binary debugging, registers and call stacks on an authorized local fixture |
| WinDbg | Crash dumps, symbols, memory and driver diagnostics |
| Visual Studio debugger | Source-level watches, locals, breakpoints and exception inspection |
| Cheat Engine | Numeric state observation in a self-authored offline lab |
| ReClass.NET | Study known or self-authored data layouts |
| Ghidra / IDA Free | Static inspection of authorized binaries |
| Detect It Easy | Executable format identification |
| dnSpyEx / ILSpy | Managed assembly inspection |
| Process Explorer / Process Monitor / VMMap | Process inventory, event traces, memory allocation diagnostics |
| Resource Hacker | Executable resource inspection |

Use official tool documentation; tools are not bundled and availability is not guaranteed. Inspect architecture (x86/x64/ARM), symbols, build type, permissions and expected values. Separate measured facts from inferred behavior. Prefer read-only observation, documented APIs and minimal privileges. Keep debug controls out of release builds.

## Owned memory-learning fixture
Use a self-authored local offline binary, optionally with source withheld until the exercise ends. Record ground truth in a separate lab notebook: synthetic entity ID, health, XYZ position, simulation tick and units. Run deterministic movement, health-change and reset scenarios. Compare debugger observations against known state. For a source-level build use watches or a debug-only telemetry interface. Do not assume a third-party game or process is authorized from the user's previous lab. Do not connect this exercise to game automation or weapon-control tasks.

## C/C++, Rust and Windows
Inspect compiler, target ABI, CMake/MSBuild/Cargo configuration and dependencies. Prefer explicit ownership and bounded buffers; review alignment, widths, lifetime, concurrency, cleanup and narrow FFI boundaries. Use warnings and sanitizers or static analysis when supported. Benchmark release and debug builds separately. For Windows drivers, verify WDK compatibility and documented signing/test paths; prefer supported virtual device interfaces. Do not disable protection mechanisms to simplify deployment.

Official starting points: https://x64dbg.com/ ; https://learn.microsoft.com/en-us/windows-hardware/drivers/debugger/ ; https://learn.microsoft.com/en-us/sysinternals/ ; https://github.com/NationalSecurityAgency/ghidra ; https://github.com/icsharpcode/ILSpy
