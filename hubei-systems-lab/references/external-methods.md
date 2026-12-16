# Engineering methods from GitHub

Use the domain reference for the problem at hand. The existing project files, toolchain and test evidence determine which steps apply.

| When | Use | What was integrated |
|---|---|---|
| A Windows crash or hang needs diagnosis | [Diagnostic method](diagnostic-method.md) | Check matching builds and symbols, assess exception or wait evidence, isolate the symptom and repeat the same workload after a repair. |
| RP2350 firmware needs a standalone USB input device | [Embedded](embedded.md) | Validate the board and SDK setup, then verify enumeration and the expected HID report before adding application logic. |
| A C++ or Rust change affects memory or behavior | [Specialist workflows](specialist-workflows.md) | Choose a supported diagnostic configuration for C++ and check Rust public behavior with a project-specific integration test. Open the included upstream excerpts from that reference when useful. |
| A recorded clip needs color tracking or profiling | [Vision](vision.md) | Use a fixed verification sample, retain the baseline, and measure both quality and latency on the same input. |
| The skill itself changes | [Evaluation method](../evals/README.md) | Compare V7 with V6 using the same task and environment, with evidence from actual outputs. |

See [sources and provenance](sources.md) for the difference between bundled excerpts and methods adapted for Hubei projects.
