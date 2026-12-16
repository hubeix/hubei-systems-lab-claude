# Specialist workflows

## C++ / Rust systems development
- Identify toolchain, target ABI, dependency versions and existing build system. Prefer explicit ownership, bounded buffers, RAII or Rust ownership, and narrow unsafe/FFI interfaces.
- Verify integer widths, alignment, object lifetime, error paths, concurrency and resource cleanup. Use compiler warnings, appropriate sanitizers/static analysis and repeatable unit tests when available.
- Benchmark a release build separately from debug builds. Measure before optimizing; report the environment and input data.
- For a C++ memory or concurrency regression, choose a supported diagnostic build for the suspected failure and run the original reproduction. Check the compiler and platform first, then apply the relevant compiler and linker flags to an isolated configuration that preserves existing presets. The [upstream CMake sanitizer excerpt](upstream/jeffallan-cpp-sanitizers.md) illustrates flag families for compatible GCC/Clang-style toolchains. Confirm availability and adapt it to the project's toolchain.
- For a Rust regression at a public API or FFI wrapper boundary, add a small integration test when exercising the public behavior is the clearest check. Use an existing fixture or a deterministic input. The [upstream integration test excerpt](upstream/jeffallan-rust-integration-tests.md) illustrates Cargo's `tests/` layout and shared setup. Replace the example library and fixture stubs with the actual project API.

## Embedded firmware and standard USB peripherals
- Confirm the exact RP2350 board revision, pinout, SDK, and USB capabilities using vendor documentation. Create a minimal build before extending an existing project.
- Select the standard mouse, keyboard, gamepad, or consumer-control profile appropriate to the actual owned peripheral. Validate descriptor consistency and legitimate identifiers with the target OS.
- Test enumeration, neutral/released reports, input correctness, disconnect/reconnect and bootloader recovery. Avoid unexpected input on a live workstation; use a dedicated test host when possible.
- Document flash procedure, build warnings, version, test observations and rollback. Do not claim a hardware test passed without actual hardware evidence.

## Computer vision
- Establish a controlled recorded or synthetic dataset, labels, lighting and resolution. Define an accuracy metric and latency budget before choosing an implementation.
- Compare a simple baseline against more complex detection approaches. Split test and tuning data; report false positives, false negatives, precision/recall when meaningful.
- Profile capture, preprocessing, inference and visualization separately. Include warm-up, device/backend versions, sample size, and percentile latency. Use non-weapon test scenes and evaluation outputs, not live targeting or protected-game automation.

## Integration decision
Build and verify one subsystem at a time. For example, a USB peripheral can be tested using an ordinary input viewer; a vision algorithm can be tested on a recording; a physics or memory experiment can be tested on an owned local fixture. Keep independent test results separate from integration claims.
