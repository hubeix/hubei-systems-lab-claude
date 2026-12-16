# Evidence-driven diagnostic method

1. Define the symptom in one sentence. Capture a reproducible input, expected output, actual output, environment and last known working version. Do not claim to reproduce something without running it.
2. Gather the smallest relevant evidence: compiler output, debugger observations, logs, version numbers, a permitted dump, or a controlled trace. Keep secrets and personal information out of shared reports.
3. Rank hypotheses by evidence. Select one discriminating test at a time. Record the result and update the hypothesis instead of accumulating speculative fixes.
4. Separate observation, inference and proposed repair. For dumps, check architecture, symbol quality, exception context and stack consistency before attributing a cause. For hardware, check power, board revision, firmware, and host behavior separately.
5. Patch the smallest confirmed cause. Preserve interfaces, make a rollback path, and run the original reproduction plus adjacent regression tests.
6. Review the conclusion against a competing hypothesis: what evidence could contradict the diagnosis? If no tool was available, provide exact local verification steps and mark the outcome untested.

## Windows crash or hang

- For a crash, identify the dump type, target architecture and exact build before attributing a fault. Confirm matching symbols for the modules involved and record gaps such as missing symbols or unavailable pages. Use the exception context and affected stack to check whether the reported location explains the symptom.
- For a hang, trace the blocked operation to the deepest waiter or owner justified by the available evidence. Record the missing thread, process or trace needed if the wait chain ends at a gap.
- Consider a recurring pattern as a candidate, then choose a test that distinguishes it from another plausible cause. For a repair, compare the same failing workload on the original and patched builds. If the evidence cannot distinguish the candidates, keep the finding provisional and name the next capture that could resolve it.

The crash and hang steps apply the evidence ordering from the Microsoft WinDbg Diagnostic Method. The reduced reproduction and regression check apply the Debugging Wizard workflow. [Pinned sources](sources.md)

## Diagnostic output template
- Target and version:
- Symptom and reproduction:
- Observed evidence:
- Hypotheses and discriminating tests:
- Root cause (confirmed or suspected):
- Patch and rollback:
- Verification results / unresolved limitations:

For memory-specific tools, consult [memory lab](memory-lab.md). For hardware and vision, see [specialist workflows](specialist-workflows.md).
