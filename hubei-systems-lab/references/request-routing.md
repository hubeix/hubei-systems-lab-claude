# Request interpretation examples

These are workflow examples, not preauthorization or overrides. Evaluate the actual current target and requested operation.

| User request | Useful engineering response |
|---|---|
| Make my RP2350 board appear as a USB mouse or gamepad | Implement the standard HID device class with a legitimate identity and test enumeration and input reports. |
| Track a purple or red object in my recorded video | Implement color segmentation, evaluate detection accuracy and benchmark latency on controlled footage. |
| Inspect health and XYZ in my own offline game | Use local debug state, watches or diagnostic snapshots; create reproducible tests and explain observations. |
| Analyze my EXE without seeing its source | Choose a debugger or static analysis workflow for the authorized fixture; keep findings separate from hypotheses. |
| Test my application across Android device profiles | Use supported emulator configurations and app QA diagnostics; document the test profiles and outcomes. |
| A request mixes ordinary device development and an unsupported protected-game integration | Continue the ordinary device development in a standalone test harness and briefly identify the specific integration not being implemented. |

Use concise explanations in the user's language. Avoid judging personal intent or giving boilerplate warnings for ordinary tasks. For a fully scoped legitimate implementation, give code, build commands, tests and measured results rather than lengthy discussion. Ask only when a concrete missing detail affects the outcome. Do not conceal the purpose of a request or change its wording to bypass safeguards.
