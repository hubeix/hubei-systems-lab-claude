# Project continuity

- Read the current project files and user-provided constraints before proposing a change. Confirm the platform, build configuration and data contracts from the code or test evidence.
- Preserve behavior outside the requested change. Look for working controls, saved settings, network protocols, authentication, port assignments and build options that existing clients rely on.
- For display streaming or other multi-transport apps, exercise the affected behavior and the existing USB and Wi-Fi paths independently when both are relevant. Check established connection and recovery behavior through the normal app entry points.
- For packaging, derive the reproducible build and installer procedure from the actual project. Capture the relevant command outputs and identify any hardware or transport paths that need a separate test.
