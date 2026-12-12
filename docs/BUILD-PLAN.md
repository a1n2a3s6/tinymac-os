# Build and Validation Plan

> Status: planning document. No image build commands are declared supported until a working prototype is committed and tested.

## 1. Objective

The first engineering objective is not a polished desktop. It is a minimal, repeatable, bootable system image that can be built, inspected, updated, and rolled back in a disposable test environment.

## 2. Build stages

### Stage A — Host preparation

- Choose a supported Linux build host or documented container environment.
- Record host OS, architecture, tool versions, disk space, and required privileges.
- Keep build credentials and signing keys out of the repository.
- Use a disposable VM for boot tests.

### Stage B — Base image prototype

- Validate the Fedora Atomic/Kinoite direction.
- Evaluate the image composition workflow.
- Define a minimal package manifest.
- Build an image from versioned configuration.
- Record the exact base image and package revisions.

### Stage C — Boot and smoke tests

Validate at minimum:
- Boot to a usable login.
- Display and input.
- Storage visibility and filesystem behavior.
- Network connectivity.
- Audio where supported by the VM or hardware.
- User creation and session startup.
- System update and rollback behavior.
- Basic diagnostics.

### Stage D — Developer profile

Add one small, documented developer profile:
- Git.
- A supported shell and terminal.
- One language toolchain selected for the prototype.
- A container workflow if it can be maintained safely.

Keep the base and optional profile clearly separated.

### Stage E — AI prototype

Only after the base and developer workflow are stable:
- Add one hosted provider adapter with explicit configuration.
- Evaluate one local inference runtime.
- Document model storage and license metadata.
- Verify that local mode does not send prompt content to a hosted endpoint.
- Test resource limits and failure isolation.

## 3. Validation matrix

| Environment | Purpose | Minimum checks |
|---|---|---|
| VM (UEFI) | Fast repeatable smoke tests | Boot, login, display, network, update/rollback |
| VM (legacy BIOS, if supported) | Compatibility discovery | Boot and recovery |
| Intel integrated graphics | Common low-power test target | Display, suspend/resume, acceleration |
| AMD graphics | Driver and Wayland validation | Display, acceleration, power |
| NVIDIA graphics | Driver and proprietary component evaluation | Boot, display, update behavior |
| Low-memory system | Resource behavior | Idle memory, swap, usability |
| Modern laptop | Power and suspend | Battery, sleep/wake, thermal behavior |

This is a proposed test matrix, not a list of currently supported devices.

## 4. Reproducibility requirements

Every prototype build should record:
- Source commit.
- Base image reference.
- Image builder version.
- Package manifest.
- Build host and architecture.
- Build command and environment.
- Resulting artifact digest.
- Test environment and results.

## 5. Release gates

Do not publish an image as an alpha release until:
- It boots on the stated test targets.
- Installation and recovery instructions have been tested.
- Update and rollback behavior is understood.
- Known issues are documented.
- Third-party licenses and notices are reviewed.
- Artifact checksums are published.
- A vulnerability reporting path exists.

## 6. Performance measurement

Record conditions before publishing results:
- Exact CPU, GPU, RAM, storage, firmware, and drivers.
- Kernel and image revision.
- Desktop configuration and enabled services.
- Power profile and thermal state.
- Test tool and version.
- Measurement interval and repetitions.

Do not compare results from different conditions as if they were directly equivalent.

## 7. Recovery and safety

Early image experiments must run in a VM or on a device with a tested recovery path. Do not ask users to replace their primary operating system with an unvalidated prototype.
