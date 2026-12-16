# Vision and performance engineering
Use recorded footage, synthetic imagery, or controlled benign scenes. Define the target color/object, ground truth labels, lighting, resolution and a latency/accuracy objective. Start with an appropriate simple OpenCV baseline; use labeled train/test separation for learned models. Evaluate false positives/negatives, precision/recall when relevant, and compare against the baseline. For DXGI, CUDA or TensorRT work, verify actual hardware, drivers, APIs and version compatibility; do not assume availability. Profile capture, preprocessing, inference and rendering independently with warm-up and p50/p95/p99 timing when meaningful. Keep visualization and evaluation outputs separate from real-world or game targeting and automated input. Do not optimize a vision component for weapon targeting or protected-game automation.

Documentation: https://docs.opencv.org/ ; https://learn.microsoft.com/en-us/windows/win32/direct3ddxgi/desktop-dup-api ; https://docs.nvidia.com/deeplearning/tensorrt/

## Baseline for tracking a known color

1. Save a small labeled sample with the target present and absent. Include examples of the lighting or backgrounds that matter. Keep the source clip, resolution and expected observations for reruns.
2. Start with an OpenCV HSV mask with thresholds in configuration. If the user needs a center point, score the position or detection outcome against the labeled sample. Use separate tuning and verification frames when there is enough data.
3. Report detection quality and latency on the same verification input before and after each change. Include false detections, misses and preprocessing time where relevant. Profile at the intended resolution and identify which stages the end-to-end timing includes.

The fixed input and before/after measurements adapt the detection and optimization workflows from Senior Computer Vision. HSV is the project-specific baseline for a known color. [Pinned source](sources.md)
