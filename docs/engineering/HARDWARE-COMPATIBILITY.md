# Hardware Compatibility Strategy

**Status:** No hardware support matrix has been validated.

## Compatibility dimensions

- CPU architecture and instruction requirements.
- Firmware mode, Secure Boot, and bootloader behavior.
- Integrated and discrete graphics, Wayland session, acceleration.
- Wi-Fi, Bluetooth, Ethernet, audio, camera, and peripherals.
- NVMe/SATA storage, encryption, suspend/resume.
- Power management and battery reporting.
- External displays, docks, touchpads, and accessibility devices.

## Test classes

| Class | Purpose |
|---|---|
| Virtual machine | Fast boot, update, rollback, and basic desktop smoke tests |
| Reference laptop | Suspend/resume, Wi-Fi, audio, battery, graphics |
| Desktop with integrated GPU | Common display and compute path |
| Discrete GPU system | Driver and local AI accelerator path |
| Older/limited hardware | Establish realistic minimum requirements |

## Report template

Include device model, CPU, RAM, GPU, storage, firmware mode, image revision, driver versions, exact steps, logs with secrets removed, and observed result. Never publish serial numbers, MAC addresses, or private identifiers.

## Support policy

Do not label a device supported from a single successful boot. Define support tiers only after repeated tests across relevant workflows and releases.
