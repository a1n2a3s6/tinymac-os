# Hardware Support Policy

> No hardware compatibility list or minimum system requirement has been validated yet.

## Support philosophy

tinymac OS aims to support a practical range of modern and older x86-64 computers, but support must be demonstrated by repeatable tests. A machine that can boot a Linux kernel is not automatically fully supported.

## Hardware areas to validate

| Area | What must be tested |
|---|---|
| CPU | Architecture, instruction-set requirements, microcode, power management |
| Memory | Idle footprint, pressure behavior, swap/zram policy |
| Graphics | Integrated and discrete GPUs, Wayland session, acceleration |
| Storage | NVMe/SATA detection, encryption, install and rollback behavior |
| Networking | Ethernet, Wi-Fi, Bluetooth, suspend/resume |
| Audio | Input/output devices, codecs, Bluetooth audio |
| Firmware | UEFI boot, Secure Boot implications, firmware updates |
| Peripherals | Keyboard, touchpad, displays, docks, cameras |

## AI workload expectations

Local model capability depends on model size, quantization, context length, runtime, memory bandwidth, available RAM/VRAM, and accelerator support. A lean operating system cannot make a model that exceeds available memory run efficiently.

The project should publish measured profiles rather than broad promises:
- CPU-only small-model profile.
- Integrated-GPU profile where supported.
- Discrete-GPU profile with driver/runtime details.
- Hosted-model profile that documents network and privacy implications.

## Reporting compatibility

A useful report includes device model, CPU, RAM, GPU, storage type, firmware mode, OS image revision, test steps, logs with secrets removed, and the exact result. Do not publish serial numbers, MAC addresses, or other device identifiers.
