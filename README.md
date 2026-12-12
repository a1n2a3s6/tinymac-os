<div align="center">

<img src="assets/brand/tinymac-mark.svg" alt="tinymac OS mark" width="112" />

# tinymac OS

### The Operating System for the AI-Native Developer.

**Built by developers. Designed for AI. Engineered for performance.**

An ambitious, open-source Linux operating-system project exploring a focused, reproducible and developer-first desktop for modern software engineering and AI workloads.

[Architecture](docs/ARCHITECTURE.md) · [Roadmap](ROADMAP.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [Issues](https://github.com/a1n2a3s6/tinymac-os/issues)

[![License: Apache-2.0](https://img.shields.io/badge/License-Apache--2.0-blue.svg)](LICENSE)
[![Status: Early design](https://img.shields.io/badge/status-early%20design-orange.svg)](ROADMAP.md)
[![Platform: Linux](https://img.shields.io/badge/platform-Linux-black.svg)](docs/ARCHITECTURE.md)
[![Contributions welcome](https://img.shields.io/badge/contributions-welcome-brightgreen.svg)](CONTRIBUTING.md)
[![Documentation checks](https://github.com/a1n2a3s6/tinymac-os/actions/workflows/docs-check.yml/badge.svg)](https://github.com/a1n2a3s6/tinymac-os/actions/workflows/docs-check.yml)

</div>

---

> [!IMPORTANT]
> **Project stage: early design and foundation.** tinymac OS is not yet a bootable operating system, installer, or daily-driver replacement. This repository currently documents the product direction, architectural constraints, development process, and implementation roadmap. Features marked as planned or under investigation are not implemented. No release images, benchmarks, or hardware-compatibility guarantees are published yet.

## Table of contents

- [What is tinymac OS?](#what-is-tinymac-os)
- [Why this project exists](#why-this-project-exists)
- [Project principles](#project-principles)
- [What we are building](#what-we-are-building)
- [Architecture at a glance](#architecture-at-a-glance)
- [AI-native by design](#ai-native-by-design)
- [Developer experience](#developer-experience)
- [Performance philosophy](#performance-philosophy)
- [Security and trust](#security-and-trust)
- [Technology direction](#technology-direction)
- [Feature and implementation status](#feature-and-implementation-status)
- [Roadmap](#roadmap)
- [Repository map](#repository-map)
- [Getting involved](#getting-involved)
- [Documentation](#documentation)
- [Licensing](#licensing)
- [FAQ](#faq)

## What is tinymac OS?

tinymac OS is an open-source operating-system initiative built around one central idea:

**A developer's operating system should make building software, working with AI, and understanding the machine feel like one coherent experience.**

Rather than treating AI as a chatbot bolted onto a traditional desktop, tinymac aims to make AI capabilities a first-class, optional part of the platform. Rather than shipping every possible desktop utility by default, it aims to provide a carefully composed base and let users add capabilities intentionally.

The project is intended for:

- Software developers who want a focused workstation.
- AI engineers and researchers who work with local and hosted models.
- People who build with coding agents and automation tools.
- Linux users who value transparent system behavior and reproducible builds.
- Contributors interested in the intersection of operating systems, developer tooling, and AI infrastructure.

The name **tinymac** describes the project's design ambition: a compact, considered, integrated desktop experience. It does not mean that the system is macOS, is derived from macOS, or is affiliated with Apple.

## Why this project exists

Modern development environments are powerful, but they can be fragmented:

- The operating system, editor, language runtimes, containers, AI tools, and model runtimes often require separate setup and maintenance.
- A default installation may include software and background services that a particular developer never uses.
- Local AI can be difficult to configure across different CPU, GPU, memory, and driver combinations.
- Reproducing a development environment across machines is often harder than it should be.
- Users need clear control over what runs, what accesses their files, and what consumes system resources.

tinymac is an attempt to address these problems through system composition, documented defaults, explicit permissions, and a developer-centered workflow.

This is not a claim that every existing distribution is bloated or insecure. It is a focused experiment in making a coherent platform for a specific audience.

## Project principles

| Principle | What it means in practice |
|---|---|
| **Developer-first** | Development workflows are designed into the platform, not treated as an afterthought. |
| **AI-native, not AI-dependent** | AI capabilities are integrated thoughtfully but remain optional; the desktop must remain useful without a model or network connection. |
| **Lean by composition** | Start with a small, understandable base and add capabilities as explicit layers. |
| **Performance with evidence** | Measure boot, idle, memory, storage, and workload behavior before making performance claims. |
| **Secure by default** | Prefer least privilege, clear boundaries, signed artifacts, and transparent update behavior. |
| **Reproducible** | Make system images declarative and builds repeatable wherever practical. |
| **Hardware-aware** | Detect capabilities and choose compatible paths instead of assuming every machine has a powerful GPU. |
| **Open and auditable** | Keep design decisions, limitations, dependencies, and contribution rules visible. |
| **User control** | Do not silently upload prompts, source code, model inputs, or telemetry. |

## What we are building

The long-term product is organized into connected layers. The boundaries are intentional: the desktop should not depend on a cloud AI provider, and the core operating system should not need every developer tool installed.

### 1. System foundation

A carefully composed Linux base with:

- Declarative image configuration.
- A small, reviewed default package set.
- Predictable updates and rollback capabilities.
- Hardware-aware defaults and sensible power behavior.
- Clear separation between the immutable/base system and user-installed applications.

### 2. Developer environment

A ready-to-extend workstation for common engineering workflows:

- Git and source-control workflows.
- Language runtimes and version management.
- Containers and isolated development environments.
- Editors, terminals, shells, and debugging tools.
- Project templates and reproducible environment definitions.

The goal is not to force every language or tool into the base image. Toolchains should be installable, removable, and versionable.

### 3. AI runtime and tooling

A provider-neutral layer for AI workflows:

- Hosted model providers through explicit user configuration.
- Local inference through compatible runtimes where hardware allows.
- Model discovery, download, storage, and lifecycle management.
- Hardware capability detection and resource-aware recommendations.
- A consistent interface for AI-powered developer workflows.

Local inference is a capability, not a promise that every model will run on every machine. Model size, quantization, context length, memory bandwidth, RAM, GPU memory, drivers, and runtime support all matter.

### 4. Desktop experience

A coherent graphical environment designed around focus and productivity:

- A carefully customized desktop shell.
- Consistent system settings and application behavior.
- Useful defaults without unnecessary visual or background complexity.
- Accessible keyboard-first workflows.
- Clear system status and resource visibility.

### 5. System intelligence

A future-facing layer that may help users understand and manage their workstation:

- Explain system state and resource usage.
- Suggest safe, reviewable configuration changes.
- Help diagnose development-environment problems.
- Orchestrate user-approved tasks.

Any system-changing action must be visible, permissioned, and reversible where technically possible. An AI agent must never receive unrestricted root access by default.

## Architecture at a glance

The following is the **target logical architecture**, not a diagram of currently shipped components.

![Conceptual tinymac OS system architecture](assets/diagrams/system-overview.svg)

```mermaid
flowchart TB
    USER["Developer"]
    DESKTOP["Desktop Experience<br/>Shell · Settings · Workflow UI"]
    DEV["Developer Layer<br/>Git · Languages · Containers · Editors"]
    AI["AI Services Layer<br/>Provider adapters · Local inference · Model manager"]
    CORE["System Foundation<br/>Linux · Updates · Drivers · Security boundaries"]
    HW["Hardware<br/>CPU · RAM · GPU · Storage · Network"]

    USER --> DESKTOP
    DESKTOP --> DEV
    DESKTOP --> AI
    DEV --> CORE
    AI --> CORE
    CORE --> HW
```

The system is intended to keep these concerns independently understandable. The AI layer should be replaceable; the developer layer should be modular; and the base should remain useful even if optional services are absent.

For the detailed design and unresolved questions, see [Architecture](docs/ARCHITECTURE.md).

## AI-native by design

AI is a major design focus, but it must not become a hidden dependency.

### Two execution paths

```mermaid
flowchart LR
    APP["AI-enabled application"]
    ROUTER["Provider interface"]
    CLOUD["Hosted provider<br/>User-configured"]
    LOCAL["Local runtime<br/>Hardware-dependent"]
    MODEL["Local model files"]

    APP --> ROUTER
    ROUTER -->|"Explicit cloud choice"| CLOUD
    ROUTER -->|"Local choice"| LOCAL
    MODEL --> LOCAL
```

**Hosted inference** can provide access to larger models without requiring local GPU memory. It depends on network connectivity, provider availability, account configuration, and the provider's own privacy and retention terms.

**Local inference** can improve offline availability and keep model inputs on-device when the selected runtime is configured accordingly. It consumes local compute, memory, storage, and power, and its performance varies substantially by hardware and model.

### AI design requirements

- Provider adapters must be replaceable; avoid hard-coding the operating system to one vendor.
- Users must be able to inspect and change the active provider.
- Cloud use must be explicit and documented.
- Local model downloads must show model identity, source, size, and license information where available.
- Model licenses are separate from the operating-system license.
- Prompts, source files, and telemetry must not be transmitted silently.
- AI-assisted system actions must show the proposed command or change before execution.
- Destructive or privileged actions require explicit confirmation and appropriate authorization.

Read [AI strategy](docs/AI-STRATEGY.md) for the planned provider and runtime boundaries.

## Developer experience

The intended workflow is simple:

1. Install or boot a supported system image.
2. Select a developer profile or add only the toolchains needed.
3. Open a project in an isolated, reproducible environment.
4. Use local or hosted AI tools according to the user's choice.
5. Update the operating system through a predictable mechanism.
6. Roll back a system update if the new deployment fails.

This workflow is a product target. The commands and interfaces will be documented only after they exist and have been tested.

## Performance philosophy

"Lightweight" is not a benchmark. "Fast" is not a measurement.

tinymac will evaluate performance using repeatable tests and published methodology. Planned measurements include:

| Area | What we intend to measure |
|---|---|
| Boot | Time from bootloader handoff to a usable desktop, with hardware and test conditions recorded. |
| Idle memory | Resident memory after a defined settling period, with background services listed. |
| CPU idle | Average CPU utilization over a documented interval. |
| Storage | Installed image size, update footprint, and application storage overhead. |
| Responsiveness | Startup and interaction latency for representative workflows. |
| AI inference | Tokens per second, memory use, model, quantization, runtime, and hardware. |
| Battery | Power draw and runtime on explicitly identified portable hardware. |

We will not publish universal performance numbers from a single machine. Comparisons must identify the hardware, firmware, kernel, drivers, desktop configuration, power profile, test duration, and software versions.

See [Performance and validation plan](docs/BUILD-PLAN.md).

## Security and trust

An operating system is a security boundary. AI features make that boundary more important, not less.

The project intends to follow these rules:

- Least privilege for services and applications.
- No default unrestricted shell or root access for AI agents.
- Clear separation between user data, project workspaces, and system configuration.
- Explicit consent before cloud requests or data sharing.
- Reviewable system changes and safe rollback paths.
- Signed release artifacts and documented verification steps when releases begin.
- Vulnerability reporting through GitHub's private security advisory process.
- A dependency inventory and license review before distributing images.

This repository is not yet a security-certified product. The controls above are requirements to implement and validate, not a claim that they are already present. See [Security model](docs/SECURITY-MODEL.md) and [Security policy](SECURITY.md).

## Technology direction

The current design direction is:

| Area | Direction | Status |
|---|---|---|
| Base distribution | Fedora Atomic family; Kinoite is the leading desktop-base candidate | Selected for prototyping; validate before release |
| Image composition | BlueBuild-style declarative image pipeline | Planned |
| Desktop | KDE Plasma with a custom, restrained configuration | Planned |
| Display stack | Wayland-first, with hardware compatibility testing | Planned |
| Custom UI components | Qt / QML where custom native UI is justified | Planned |
| Local AI runtime | llama.cpp and/or Ollama behind an abstraction | Under evaluation |
| Hosted AI | Provider adapters configured by the user | Planned |
| Developer isolation | Containers and reproducible project environments | Planned |
| Distribution | Free and open source | Project commitment |

These are architectural choices under validation, not a claim that the stack has been integrated. The project may change a component when testing or licensing review shows a better option. See [Architecture decisions](docs/DECISIONS/0001-platform-foundation.md).

## Feature and implementation status

The status labels below are deliberately conservative.

| Capability | Status | Notes |
|---|---|---|
| Project vision and principles | Documented | This repository |
| Initial architecture | Documented / evolving | See architecture document |
| Base image definition | Not implemented | Planned for the first build milestone |
| Bootable ISO | Not available | No installation media published |
| Installer | Not implemented | Design comes after image validation |
| Custom desktop configuration | Not implemented | Design direction selected |
| Developer profiles | Not implemented | Planned |
| AI provider interface | Not implemented | Planned |
| Local model manager | Not implemented | Runtime selection under evaluation |
| Hardware detection | Not implemented | Requirements to be defined |
| Update and rollback UX | Not implemented | Depends on base image validation |
| Release signing and verification | Not implemented | Required before public releases |
| Automated hardware test matrix | Not implemented | Planned as the project matures |

A documented idea is not an implemented feature. Please use the roadmap and release notes for the current state.

## Roadmap

The roadmap is milestone-based rather than date-based. Milestones move only when their acceptance criteria are met.

- [x] Create the public project repository and foundational documentation.
- [ ] **M0 — Technical validation:** build a minimal base image in a disposable test environment; verify boot, update, rollback, and hardware discovery.
- [ ] **M1 — Developer workstation prototype:** define the base package set and a reproducible developer profile.
- [ ] **M2 — Desktop prototype:** implement and test the desktop configuration and core user experience.
- [ ] **M3 — AI integration prototype:** add provider configuration and one local inference path with explicit privacy controls.
- [ ] **M4 — Alpha image:** publish a clearly labeled experimental image with checksums, known issues, and recovery instructions.
- [ ] **M5 — Public beta:** establish supported hardware, update policy, security review, and release automation.

See [ROADMAP.md](ROADMAP.md) for scope, exit criteria, and risks.

## Repository map

```text
tinymac-os/
├── .github/
│   ├── ISSUE_TEMPLATE/
│   └── PULL_REQUEST_TEMPLATE.md
├── assets/
│   └── brand/
│       └── tinymac-mark.svg
├── docs/
│   ├── DECISIONS/
│   ├── AI-STRATEGY.md
│   ├── ARCHITECTURE.md
│   ├── BUILD-PLAN.md
│   ├── LICENSING.md
│   └── SECURITY-MODEL.md
├── .editorconfig
├── .gitattributes
├── .gitignore
├── ARCHITECTURE.md
├── CODE_OF_CONDUCT.md
├── CODEOWNERS
├── CONTRIBUTING.md
├── LICENSE
├── NOTICE
├── README.md
├── ROADMAP.md
├── SECURITY.md
└── SUPPORT.md
```

The tree will grow as implementation begins. Empty directories are not committed; planned components are described in the architecture and roadmap documents.

## Getting involved

You do not need to be an operating-systems expert to help. Useful early contributions include:

- Reviewing architectural assumptions and identifying hidden complexity.
- Testing the proposed base distribution in virtual machines.
- Researching hardware compatibility and driver constraints.
- Reviewing AI runtime licensing and privacy implications.
- Improving documentation, diagrams, and contributor onboarding.
- Proposing measurable acceptance criteria for milestones.

Before opening a large pull request, please start a discussion or issue so the design can be reviewed. Read [CONTRIBUTING.md](CONTRIBUTING.md) and follow the project's [Code of Conduct](CODE_OF_CONDUCT.md).

## Documentation

| Document | Purpose |
|---|---|
| [Architecture](docs/ARCHITECTURE.md) | System layers, boundaries, components, and design constraints |
| [AI strategy](docs/AI-STRATEGY.md) | Local and hosted AI, provider abstraction, privacy, model lifecycle |
| [Security model](docs/SECURITY-MODEL.md) | Threat model, trust boundaries, and security requirements |
| [Build plan](docs/BUILD-PLAN.md) | Prototype sequence, validation, and release gates |
| [Architecture decision record 0001](docs/DECISIONS/0001-platform-foundation.md) | Rationale and validation plan for the initial platform direction |
| [Roadmap](ROADMAP.md) | Milestones and acceptance criteria |
| [Licensing](docs/LICENSING.md) | Project license and third-party license boundaries |
| [Contributing](CONTRIBUTING.md) | How to propose, implement, and review changes |
| [Security policy](SECURITY.md) | How to report vulnerabilities responsibly |
| [Support](SUPPORT.md) | Where to ask questions and request help |

## Licensing

The original project materials in this repository are licensed under the **Apache License 2.0**, unless a file or directory explicitly states otherwise. The full license is in [LICENSE](LICENSE).

Apache-2.0 is a permissive license with explicit copyright and patent license grants, redistribution conditions, and warranty/liability disclaimers. It does not relicense Linux, Fedora, KDE Plasma, third-party packages, AI models, fonts, icons, or other upstream components. Each component retains its own license and trademark rules.

The project will maintain third-party attribution and license information as dependencies and distributable images are introduced. Read [Licensing](docs/LICENSING.md).

## FAQ

<details>
<summary><strong>Is tinymac OS ready to install?</strong></summary>

No. There is no bootable ISO, installer, or supported release yet. The repository is in its foundation and design stage.
</details>

<details>
<summary><strong>Is this a macOS clone?</strong></summary>

No. The name communicates an ambition for a compact and integrated experience. The project is Linux-based and is not affiliated with Apple or macOS.
</details>

<details>
<summary><strong>Will AI work without an internet connection?</strong></summary>

The goal is to support local inference where compatible hardware and models allow it. Hosted AI requires network access. Local inference capability and performance will depend on the selected runtime, model, quantization, memory, GPU, and drivers.
</details>

<details>
<summary><strong>Will it run on old or low-end computers?</strong></summary>

Hardware support is a major design goal, but no minimum or recommended requirements have been validated yet. We will publish requirements only after testing real hardware and virtual machines.
</details>

<details>
<summary><strong>Will the operating system be free?</strong></summary>

The project intends to distribute its own work free of charge under open-source terms. Third-party services, optional hosted AI providers, and some model licenses may have separate costs or conditions.
</details>

<details>
<summary><strong>Can I use it commercially?</strong></summary>

The original materials covered by Apache-2.0 may be used under that license's terms. This does not automatically grant rights to third-party software, trademarks, models, or services bundled with a future image.
</details>

<details>
<summary><strong>Why not build a new Linux distribution from scratch?</strong></summary>

The project is focused on the developer and AI experience, not on maintaining an entire distribution ecosystem. Building on an established base allows effort to go toward integration, reproducibility, security, and usability.
</details>

## A note on project claims

We want this repository to earn trust through implementation. If a feature is not built, it will be labeled as planned. If a benchmark has not been run, no number will be published. If a component's license or compatibility is uncertain, that uncertainty will be documented.

**The goal is not to look finished. The goal is to build something worth using.**

---

<div align="center">

**tinymac OS** · Open source, built in the open.

[GitHub Issues](https://github.com/a1n2a3s6/tinymac-os/issues) · [Report a bug](https://github.com/a1n2a3s6/tinymac-os/issues)

</div>
