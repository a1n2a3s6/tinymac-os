# System Architecture

> Status: evolving design. This document describes the intended architecture; it is not a statement that these components have been implemented.

## 1. Architectural goals

tinymac OS aims to be:

- A developer-first Linux desktop.
- AI-capable without being AI-dependent.
- Declarative and reproducible at the system-image level.
- Modular, with a small core and optional capability layers.
- Secure by default, especially around privileged operations and data movement.
- Maintainable by a small open-source team.

## 2. Layer model

```mermaid
flowchart TB
    subgraph UX["User experience"]
      SHELL["Desktop shell"]
      SETTINGS["System settings"]
      WORKFLOW["Developer workflows"]
    end
    subgraph APPS["User-space capabilities"]
      DEV["Developer toolchains"]
      AIUI["AI applications and adapters"]
      APPSBOX["Applications and containers"]
    end
    subgraph PLATFORM["Platform services"]
      MODEL["AI runtime manager"]
      UPDATE["Update and rollback"]
      HW["Hardware discovery"]
      POLICY["Permission and policy layer"]
    end
    subgraph BASE["System foundation"]
      OS["Linux kernel and base userspace"]
      DRIVERS["Drivers and firmware interfaces"]
      INIT["Boot and service management"]
    end
    UX --> APPS
    APPS --> PLATFORM
    PLATFORM --> BASE
```

The diagram is a target decomposition. It does not imply that every box is a separate daemon or process. Process boundaries should be introduced only where they improve security, reliability, or maintainability.

## 3. System foundation

The base layer is responsible for:

- Booting supported hardware.
- Kernel, firmware, and driver integration.
- Core userspace and service management.
- Networking, storage, audio, and display foundations.
- System update and rollback behavior.
- Trust roots and release verification.

The base should contain only components required for a functional and maintainable system. "Minimal" must not mean removing security updates, accessibility support, hardware compatibility, or essential diagnostic tools.

## 4. Image and update model

The leading direction is an image-based / atomic desktop foundation. The intent is to:

- Describe the system image declaratively.
- Make system state reproducible from versioned inputs.
- Separate the operating-system deployment from user project data.
- Support rollback to a known previous deployment.
- Publish source revision and build metadata with each release.

The exact base distribution and image builder remain subject to a working prototype and license review. See [ADR 0001](decisions/0001-platform-foundation.md).

## 5. Developer layer

Developer tools should be composed as optional profiles or isolated environments rather than forcing every language ecosystem into the base.

Potential capabilities:
- Git and common source-control helpers.
- Shell and terminal tooling.
- Language toolchains and version managers.
- Container engines and development containers.
- Editors, debuggers, and build systems.
- Reproducible project definitions.

A project environment should be scoped to the project and should not require administrator access for routine builds.

## 6. AI layer

The AI layer should expose a stable capability interface to applications while allowing different execution providers.

Core concepts:
- Provider adapter: connects to a hosted or local inference backend.
- Model metadata: records model identity, format, license, and resource requirements where known.
- Runtime manager: starts, stops, and monitors local inference processes.
- Policy boundary: controls file access, network access, and privileged operations.
- User interface: displays provider choice, status, and data-flow information.

The AI layer must not be required for boot, login, desktop operation, or core development tasks.

## 7. Desktop layer

KDE Plasma is the leading desktop foundation for the prototype. Customization should prioritize:

- Consistency and usability over decorative complexity.
- Keyboard navigation and accessibility.
- Clear system status and settings.
- Stable upstream compatibility.
- A small number of custom components with clear maintenance ownership.

Qt/QML is a candidate for custom UI components when native integration is justified. The project should prefer upstream settings and APIs over maintaining a fork of the entire desktop.

## 8. Data and storage boundaries

The architecture should distinguish:

| Data class | Examples | Intended handling |
|---|---|---|
| System state | Base image, system configuration | Managed by the image/update mechanism |
| User data | Documents, credentials, personal files | User-owned; never overwritten by routine image updates |
| Project data | Source trees, build outputs, dev containers | User-controlled and isolated per project |
| Model data | Model weights, caches, metadata | Stored separately from the base image |
| Secrets | API keys, tokens, private credentials | Dedicated secret storage; never committed or logged |
| Diagnostics | Logs, crash reports | Local by default; export only with user consent |

## 9. Service design

Every always-on service should have:
- A documented purpose.
- A clear owner and upstream source.
- A reason it belongs in the base image.
- A privilege and network-access profile.
- A measurable resource cost.
- A disablement or removal strategy when safe.

## 10. Hardware abstraction

The platform must not assume the presence of a discrete GPU or a specific vendor.

Capability detection should distinguish:
- CPU instruction support.
- System memory and available memory.
- GPU vendor, model, memory, and driver state.
- Storage capacity and available space.
- Network availability.
- Power and thermal constraints where exposed.

AI runtime selection should use capability checks and conservative resource estimates. It should never promise that a model will run merely because a device has an accelerator.

## 11. Build and release pipeline

Target flow:

```mermaid
flowchart LR
    SRC["Versioned source"] --> CHECK["Static checks"]
    CHECK --> BUILD["Declarative image build"]
    BUILD --> TEST["VM smoke tests"]
    TEST --> REVIEW["Release review"]
    REVIEW --> SIGN["Sign and checksum"]
    SIGN --> PUB["Publish artifacts"]
```

Each release should be traceable to:
- Source commit.
- Base image and upstream versions.
- Build configuration.
- Dependency/license inventory.
- Test results.
- Artifact checksum and signature.

## 12. Architectural constraints

- Do not fork large upstream projects without a compelling maintenance case.
- Do not couple the desktop to one AI provider.
- Do not give an AI agent unrestricted root privileges.
- Do not store model weights in the immutable base image by default.
- Do not silently collect telemetry or transmit project content.
- Do not remove security or accessibility components merely to reduce package count.
- Do not publish an image without a recovery path and clear known issues.

## 13. Open questions

- Which Fedora Atomic variant provides the best long-term base for the target workflow?
- Which image composition tooling is easiest to maintain and reproduce?
- Which local inference runtime offers the best compatibility/maintenance trade-off?
- How should optional developer profiles be distributed?
- Which hardware classes will be supported in the first alpha?
- What is the simplest secure model for agent permissions and command execution?

These questions should be closed through prototypes and recorded decisions, not assumptions.
