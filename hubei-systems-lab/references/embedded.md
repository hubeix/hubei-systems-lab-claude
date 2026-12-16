# Embedded and standard USB peripherals
Confirm the exact RP2350 board and revision, pinout, voltage, SDK version and USB role support before editing or flashing. Use vendor documentation, Pico SDK and TinyUSB where appropriate. Standard HID classes include mouse, keyboard, gamepad and consumer-control (media remote); CDC and composite interfaces are separate legitimate options. Use legitimate assigned or development device identifiers. Do not clone a trusted device's identity to evade an access or integrity check.

For an ordinary standalone peripheral, validate descriptor consistency, enumeration in a device viewer, expected neutral/released reports, reconnect, suspend/resume and bootloader recovery. Use a dedicated test host if needed. Record firmware version, compiler and build output, pinout assumptions, flashing procedure and rollback. Never report a hardware pass without hardware evidence.

## Bring up a standalone RP2350 HID device

1. Read the project's board and toolchain settings before choosing a baseline. Use the vendor-supported board profile for the actual hardware and a TinyUSB device example from the project's Pico SDK revision where possible.
2. Build and test a minimal device before adding the application's input logic. For a media remote, test one consumer-control action and its release. For a mouse or gamepad, use one explicit local trigger and check the expected report in a controlled input viewer.
3. Isolate failures by stage. If the host cannot enumerate the device, check the USB configuration and board setup first. If it enumerates but input is missing or mapped incorrectly, compare the report ID when present, payload size and field layout with the descriptor. Check that firmware sends the expected neutral or released state.
4. After adding PIO, timers or other project features, repeat the same USB test and measure on the board if timing matters. Record build output and host observations as separate results.

This adapts the board-constraints and verification steps from Jeffallan Embedded Systems to standalone HID work. The Pico examples list supported TinyUSB device targets, including a composite HID example. [Pinned skill source](sources.md) · [Official Pico SDK examples](https://github.com/raspberrypi/pico-examples#usb-device)

For benign sensor experiments, keep measurement and logging independent of actuation. Do not develop weapon-control or protected-game automation integrations.

Documentation: https://www.raspberrypi.com/documentation/microcontrollers/ ; https://docs.tinyusb.org/en/latest/ ; https://www.usb.org/hid
