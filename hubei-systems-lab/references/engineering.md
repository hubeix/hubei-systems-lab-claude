# Engineering workflows

## Memory and binary debugging
- Determine architecture, binary type, debug symbols and scope. Reproduce on a minimal owned fixture when necessary.
- Select WinDbg for dumps/symbols, x64dbg for authorized native runtime analysis, Ghidra for static analysis, dnSpy-compatible tooling for managed assemblies, or Visual Studio debugger for source-level work.
- Record address-space assumptions, data sizes, process lifetime, access errors and reproducible observations. Use documented APIs and test-only values. Distinguish a measured address or field from a hypothesis.
- Validate against a known fixture, report actual results and avoid unnecessary privileges.

## Firmware and USB HID
- Confirm board revision, USB device/host capabilities, SDK version, power and wiring. Do not assume that a board supports every simultaneous USB role.
- Use standard USB HID classes and correct report descriptors for the desired legitimate interface. Consumer control is suitable for media remotes; a composite device can expose separate standard interfaces.
- Verify enumeration, expected reports, disconnect/reconnect, suspend/resume and recovery. Use USBView or OS device diagnostics. Respect VID/PID allocation and product identity requirements.
- Include board build instructions and a recovery path; prefer documented flashing tools and a safe test host.

## Computer vision and latency
- Define the scene, lighting, target features, dataset permission, metrics and hardware constraints. For color tracking, start with HSV segmentation and a recorded or synthetic frame sequence. For detection, benchmark on a labeled dataset.
- Separate capture, processing, inference and visualization benchmarks. Record resolution, frame rate, stage timings, warm-up and p50/p95/p99 latency where practical.
- For robotics research use a non-weapon simulator or supervised benign demonstration; keep outputs as evaluation telemetry until an appropriate safe integration is established.

## Virtual devices and Android compatibility
- Use documented OS virtual device APIs, supported emulator profiles and app-owned diagnostic interfaces. Distinguish legitimate device capability testing from pretending to be another device to bypass an integrity check.
- Validate app behavior across the intended OS versions, display sizes, input types and network conditions. Log test profile and observed compatibility issues.

## Local simulation and games
- Use a self-authored test scene with explicit state and telemetry for input latency, motion, physics, animation and controller compatibility. Use a local debug build or supported modding interface where authorized.
- Keep test data deterministic with reproducible seeds, fixed scenarios and baseline measurements. Do not integrate automated aiming or recoil correction into a third-party game or evade anti-cheat.

## Delivery checklist
- Source changes and files, build/runtime dependencies, exact build command, test cases and expected results, actual verification, known limitations, rollback.
