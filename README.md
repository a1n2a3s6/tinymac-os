<div align="center">

<img src="assets/brand/tinymac-mark.svg" width="104" alt="tinymac OS mark" />

# tinymac OS

### A workstation, rethought for the AI-native era.

**Less friction. More control. A better place to build.**

An open-source Linux platform in development for people who build software, shape AI, and want their workstation to work *with* them — not get in their way.

[Explore the vision](docs/product/PRODUCT-VISION.md) · [System architecture](docs/architecture/README.md) · [Roadmap](ROADMAP.md) · [Build status](docs/operations/PROJECT-STATUS.md)

[![License: Apache-2.0](https://img.shields.io/badge/License-Apache--2.0-8B9CFB?style=for-the-badge&labelColor=111827)](LICENSE)
[![Stage: Foundation](https://img.shields.io/badge/STAGE-FOUNDATION-56D6C5?style=for-the-badge&labelColor=111827)](ROADMAP.md)
[![Platform: Linux](https://img.shields.io/badge/PLATFORM-LINUX-E8EDF7?style=for-the-badge&labelColor=111827)](docs/architecture/PLATFORM-STRATEGY.md)
[![Docs CI](https://img.shields.io/github/actions/workflow/status/a1n2a3s6/tinymac-os/docs-check.yml?style=for-the-badge&label=DOCS%20CI)](https://github.com/a1n2a3s6/tinymac-os/actions/workflows/docs-check.yml)
[![Contributions](https://img.shields.io/badge/CONTRIBUTIONS-OPEN-8B9CFB?style=for-the-badge&labelColor=111827)](CONTRIBUTING.md)

<br/>

[Website](https://anasalhelaly.com) · [Instagram](https://www.instagram.com/anas.alhelaly/) · [GitHub](https://github.com/a1n2a3s6)

</div>

---

> [!IMPORTANT]
> **Honest project status — December 2026**
>
> tinymac OS is an early engineering prototype, not a daily-use distribution. The draft M0 branch now builds a non-published OCI archive with SPDX/CycloneDX SBOMs and generates a BIOS/UEFI ISO; the ISO structure, boot catalog, checksum, and CI artifact upload have passed. A previous QEMU check proved only that the VM process stayed alive. The current workflow adds guest framebuffer capture and OCR-based boot-progress detection; its result is pending inspection. No usable live desktop, completed installation, physical-hardware compatibility, update/rollback, public image, or release has been demonstrated. Every capability remains proposed until its own repeatable test proves it exists.

<div align="center">

## THE IDEA

# Your machine should feel like a studio for making things.

A focused Linux foundation. A considered desktop. A developer environment that can grow with the project. AI that is powerful when invited, quiet when not, and never in control of your computer by default.

</div>

## Current implementation snapshot

**M0 → Alpha 0.1 · First tinymac-owned image profile — validation in progress**

- [Draft implementation PR #2](https://github.com/a1n2a3s6/tinymac-os/pull/2) contains the image recipe and non-publishing OCI/ISO validation pipelines.
- The current candidate is based on Fedora Kinoite 45 and adds a defined developer CLI/toolchain profile: Git, network/JSON utilities, Python, Node.js, native build tools, terminal utilities, and a tinymac release identity file.
- The KDE Plasma session is still the upstream Kinoite desktop. A custom Plasma experience, AI services, custom installer, and hardware-specific driver profiles are not part of this candidate.
- CI checks the selected base tag against `config/base-image.lock` before composition. This is a tag-drift guard, not proof that BlueBuild consumes an immutable digest.
- Earlier OCI/SBOM and ISO structure/boot-catalog runs passed, but those artifacts predate the Alpha package profile and are not Alpha release candidates.
- Candidate build and test runs are listed in [GitHub Actions](https://github.com/a1n2a3s6/tinymac-os/actions). Do not treat queued, cancelled, or still-running jobs as passing evidence.
- The guest display test captures QEMU framebuffer screenshots and OCR output. A recognizable bootloader string is not sufficient evidence of a usable live session; screenshots still require manual inspection.
- No released ISO, public GHCR image, successful installation-to-disk test, update/rollback proof, or physical-hardware compatibility claim exists.

The release contract is [Alpha 0.1 acceptance plan](docs/operations/ALPHA-0.1.0-ACCEPTANCE.md). Track evidence in the [M0 build log](docs/operations/BUILD-LOG.md) and [project status](docs/operations/PROJECT-STATUS.md).

## 01 / The thesis

The modern developer workstation is a collection of powerful pieces that do not always behave like one system.

A developer may configure the operating system, shell, editor, language runtimes, containers, GPU drivers, model runtimes, AI providers, credentials, and project environments separately. The result can be capable — but fragmented, difficult to reproduce, and hard to reason about.

**tinymac OS is an attempt to make those pieces feel intentional.**

We are exploring an integrated, developer-first Linux platform with three defining characteristics:

- **A composed system, not a crowded one.** A carefully maintained foundation, with optional capabilities layered on top.
- **AI as a platform capability, not a platform dependency.** Local and hosted AI workflows should be available through explicit choices, while the operating system remains useful offline and without AI.
- **Control as a design principle.** Users should understand what runs, what changes, what accesses their data, and what leaves their machine.

This is not a claim that existing Linux distributions are inadequate. It is a focused product and engineering experiment for a particular kind of workstation.

## 02 / What tinymac is — and is not

| tinymac OS is | tinymac OS is not |
|---|---|
| A Linux-based, open-source operating-system project | A macOS derivative or Apple product |
| Designed around software development and AI workflows | A promise that every AI model runs on every computer |
| Modular: a focused base with optional capability layers | A giant preinstalled bundle of every developer tool |
| Interested in reproducibility, transparency, and rollback | A benchmark claim without published test evidence |
| Built in public, with documented decisions | A finished distribution today |

The name *tinymac* expresses an ambition for a compact, coherent experience. It does not imply technical derivation from macOS or affiliation with Apple.

## 03 / The experience we are aiming for

<div align="center">

![tinymac OS conceptual system layers](assets/diagrams/system-overview.svg)

<sub>Conceptual architecture illustration. It represents design intent, not a screenshot or shipped implementation.</sub>

</div>

### One platform. Distinct responsibilities.

| Layer | Responsibility | Design rule |
|---|---|---|
| **Experience** | Desktop, settings, workflow surfaces, accessibility | Calm, consistent, keyboard-friendly |
| **Developer** | Toolchains, containers, editors, project environments | Optional, reproducible, isolated |
| **AI services** | Provider adapters, local runtimes, model metadata | Provider-neutral, explicit, inspectable |
| **Platform** | Updates, hardware discovery, policy, diagnostics | Predictable, testable, recoverable |
| **Foundation** | Linux, drivers, boot, base userspace | Small, secure, maintainable |

The boundaries matter. A hosted model provider must not become a dependency of the desktop. A custom interface must not require a custom kernel. An AI assistant must not gain unrestricted system privileges simply because it can generate commands.

Explore the [architecture map](docs/architecture/README.md) and [system boundaries](docs/architecture/SYSTEM-BOUNDARIES.md).

## 04 / AI-native, without the AI lock-in

AI is changing how software is written, tested, explored, and operated. The workstation should make room for that shift without handing away user choice.

<div align="center">

![AI execution paths](assets/diagrams/ai-execution.svg)

</div>

### Two paths. One user-owned decision.

**Local inference** can keep model inputs on the device and may work offline. Its practical capability depends on RAM, VRAM, memory bandwidth, CPU/GPU support, model size, quantization, context length, drivers, and runtime.

**Hosted inference** can expose larger models without requiring equivalent local hardware. It requires connectivity and introduces provider-specific account, cost, retention, and data-processing terms.

The intended AI layer will:

- Offer replaceable provider adapters instead of hard-wiring one vendor.
- Make the active execution path visible.
- Explain when data is about to leave the device.
- Keep credentials out of project files, logs, and source control.
- Present model source, size, and license metadata where available.
- Make generated system changes reviewable before execution.
- Keep AI optional: no model, provider account, or internet connection should be required to use the core desktop.

**No unrestricted root agent. No silent uploads. No invisible provider choice.**

Read the [AI architecture](docs/ai/README.md), [AI safety model](docs/ai/AI-SAFETY.md), and [data-flow policy](docs/ai/PRIVACY-AND-DATA-FLOW.md).

## 05 / A developer environment that does not fight back

The aim is not to install every compiler, SDK, editor, and runtime into the base image. That creates a different kind of bloat and makes maintenance harder.

Instead, tinymac is being designed around composable developer capabilities:

- Project-scoped environments.
- Container-first workflows where appropriate.
- Documented language and runtime profiles.
- Reproducible tool versions.
- Clear separation between system packages and project dependencies.
- A useful terminal and source-control workflow.
- AI tools that can be enabled without coupling the entire system to them.

A developer should be able to understand the environment, reproduce it on another machine, and remove a capability without destabilizing the operating system.

See [developer experience](docs/product/DEVELOPER-EXPERIENCE.md) and [environment model](docs/architecture/DEVELOPER-ENVIRONMENTS.md).

## 06 / Performance is a result, not a slogan

We want tinymac to feel responsive and use resources deliberately. We will not call it lightweight merely because the package list is short.

Performance work must account for the whole system: desktop compositing, background services, drivers, storage, update mechanisms, application startup, and the actual workload.

Planned measurement areas:

| Dimension | Evidence we intend to publish |
|---|---|
| Boot | Defined start/end markers, hardware, firmware, and repeated trials |
| Idle footprint | RAM, swap/zram, CPU activity, services, settling interval |
| Responsiveness | Application launch and interaction latency |
| Storage | Installed footprint, update size, model/cache growth |
| Power | Power profile, workload, battery and device details |
| AI inference | Model, quantization, context, runtime, backend, tokens/sec, memory |
| Reliability | Boot success, update success, rollback and recovery outcomes |

Every result must include enough context to reproduce it. We will publish methodology before publishing performance claims.

Read [performance methodology](docs/engineering/PERFORMANCE-METHODOLOGY.md).

## 07 / Security is part of the product

A developer workstation contains source code, credentials, private keys, customer data, and access to production systems. AI integrations increase the number of ways information and instructions can cross trust boundaries.

Our design requirements include:

- Least privilege for services and applications.
- Explicit consent for cloud inference and external data transfer.
- Separation between untrusted project content and system administration.
- No default unrestricted root access for AI agents.
- Reviewable commands and permission-scoped actions.
- Signed and traceable release artifacts before public distribution.
- Dependency and license inventories for shipped images.
- A documented vulnerability disclosure and incident process.

These are requirements, not a certification claim. The mechanisms must be implemented, tested, and reviewed before they can be described as protections in a release.

Start with the [threat model](docs/security/THREAT-MODEL.md), [supply-chain security plan](docs/security/SUPPLY-CHAIN.md), and [security policy](SECURITY.md).

## 08 / Technical direction

The current direction is deliberately explicit — and still subject to prototype validation.

| Domain | Current direction | Confidence / status |
|---|---|---|
| Base | Fedora Atomic family; Kinoite is the leading candidate | Prototype validation required |
| Image composition | Declarative BlueBuild workflow | Planned |
| Desktop | KDE Plasma, carefully customized | Planned |
| Display | Wayland-first | Planned; hardware validation required |
| Custom interface | Qt / QML where justified | Selective use under consideration |
| Local inference | llama.cpp and/or Ollama behind an adapter | Evaluation |
| Hosted inference | User-configured provider adapters | Planned |
| Development isolation | Containers and reproducible project environments | Planned |
| Distribution | Free and open source | Project commitment |

Technology selection is not a popularity contest. A component must be maintainable, compatible with the base, appropriately licensed, and justified by a real user need.

See [platform strategy](docs/architecture/PLATFORM-STRATEGY.md) and the [decision records](docs/decisions/README.md).

## 09 / Implementation truth

The table below is the source of truth for project maturity. A document describing a capability does not mean that capability exists.

| Subsystem | Status | What would make it real |
|---|---|---|
| Public repository and project charter | **Documented** | Published and reviewed |
| Architecture and design constraints | **Documented / evolving** | ADRs updated as prototypes teach us |
| Declarative base image | **Initial recipe in draft PR** | Merged recipe, schema validation, and successful image build |
| Bootable image | **Not available** | Project-generated artifact and VM boot evidence |
| Installer and recovery flow | **Not implemented** | Tested installation and recovery path |
| Desktop configuration | **Not implemented** | Working session tested on target hardware |
| Developer profiles | **Not implemented** | Installable profiles and sample project validation |
| AI provider interface | **Not implemented** | Working adapter, tests, privacy review |
| Local model workflow | **Not implemented** | Hardware-specific runtime validation |
| Performance baseline | **Not measured** | Published scripts, methodology, raw results |
| Release signing and SBOM | **Not implemented** | Verifiable release pipeline |

### Current release channel

There is no stable, beta, alpha, or nightly OS image yet. Do not install this repository as an operating system. The first release will be explicitly experimental and will include recovery instructions and known limitations.

## 10 / Roadmap — prove the foundation first

Milestones are outcome-based, not calendar promises.

| Milestone | Focus | Exit evidence |
|---|---|---|
| **M0 · Platform proof** | Base image, build toolchain, VM boot | Reproducible build, boot, update and rollback test |
| **M1 · Developer core** | Minimal system and first developer profile | Sample project builds from documented environment |
| **M2 · Desktop experience** | Plasma configuration and core workflows | Usable session and hardware validation |
| **M3 · AI foundation** | Provider interface and one local path | Privacy tests, resource profile, failure isolation |
| **M4 · Experimental image** | First public image | Checksums, build provenance, recovery guide |
| **M5 · Public beta process** | Hardware matrix, support, security | Release gates and maintenance policy satisfied |

Detailed scope, dependencies, risks, and acceptance criteria live in [ROADMAP.md](ROADMAP.md).

## 11 / Repository architecture

This repository is being organized as an engineering workspace, not a single README with a few notes.

```text
tinymac-os/
├── .github/                 # Community workflows, templates, automation
├── assets/                  # Original project-owned visual assets
├── config/                  # Future declarative system configuration
├── docs/
│   ├── ai/                  # AI runtime, provider, privacy and safety
│   ├── architecture/        # Platform layers and technical boundaries
│   ├── decisions/           # Architecture Decision Records (ADRs)
│   ├── engineering/         # Build, test, performance and hardware
│   ├── operations/          # Release, support and project status
│   ├── product/             # Vision, personas and experience principles
│   └── security/            # Threat model and supply-chain controls
├── image/                   # Future image definition and build inputs
├── packages/                # Future package groups and profiles
├── scripts/                 # Repository validation and future tooling
├── tests/                   # Future automated and integration tests
├── CONTRIBUTING.md
├── GOVERNANCE.md
├── LICENSE
├── README.md
└── ROADMAP.md
```

Directories marked **future** will appear when their first real implementation is committed. We do not create empty scaffolding merely to make the tree look large.

Browse the [documentation index](docs/README.md), [engineering handbook](docs/engineering/README.md), and [project status](docs/operations/PROJECT-STATUS.md).

## 12 / Contribute to the foundations

The highest-value contributions at this stage are not random features. They are careful reviews and prototypes that reduce uncertainty.

You can help by:

- Reviewing the base distribution and image composition strategy.
- Testing boot and update behavior in disposable virtual machines.
- Researching GPU, Wi-Fi, audio, suspend, and firmware compatibility.
- Evaluating AI runtimes and their licenses.
- Reviewing the permission model for AI-assisted actions.
- Improving the build, test, and release pipeline.
- Challenging assumptions with evidence and reproducible experiments.

Before a large implementation, open an issue describing the problem and proposed approach. Read [CONTRIBUTING.md](CONTRIBUTING.md), [governance](GOVERNANCE.md), and the [Code of Conduct](CODE_OF_CONDUCT.md).

## 13 / Documentation atlas

| Area | Start here |
|---|---|
| Project purpose | [Product vision](docs/product/PRODUCT-VISION.md) |
| Who it is for | [Personas and use cases](docs/product/USER-PERSONAS.md) |
| User experience | [Experience principles](docs/product/EXPERIENCE-PRINCIPLES.md) |
| System design | [Architecture index](docs/architecture/README.md) |
| Platform choice | [Platform strategy](docs/architecture/PLATFORM-STRATEGY.md) |
| Developer setup | [Developer environments](docs/architecture/DEVELOPER-ENVIRONMENTS.md) |
| AI design | [AI index](docs/ai/README.md) |
| AI permissions | [AI safety](docs/ai/AI-SAFETY.md) |
| Privacy | [Data flow](docs/ai/PRIVACY-AND-DATA-FLOW.md) |
| Threats | [Threat model](docs/security/THREAT-MODEL.md) |
| Dependencies | [Supply-chain security](docs/security/SUPPLY-CHAIN.md) |
| Hardware | [Compatibility strategy](docs/engineering/HARDWARE-COMPATIBILITY.md) |
| Performance | [Measurement methodology](docs/engineering/PERFORMANCE-METHODOLOGY.md) |
| Testing | [Test strategy](docs/engineering/TESTING-STRATEGY.md) |
| Releases | [Release engineering](docs/operations/RELEASE-ENGINEERING.md) |
| Decisions | [ADR index](docs/decisions/README.md) |
| Licensing | [License guide](docs/LICENSING.md) |

## 14 / Licensing and upstream respect

Original project materials are licensed under [Apache License 2.0](LICENSE), unless a file says otherwise.

That license does **not** relicense Linux, Fedora, KDE Plasma, Qt, BlueBuild, third-party packages, fonts, icons, model weights, datasets, or hosted services. Every upstream component retains its own license and trademark rules. Before shipping an image, the project must maintain an accurate component inventory, required notices, and applicable source-offer or redistribution obligations.

See [licensing policy](docs/LICENSING.md).

## 15 / Project identity

tinymac OS is developed in the open.

<div align="center">

**Project website & creator**

[anasalhelaly.com](https://anasalhelaly.com) · [@anas.alhelaly](https://www.instagram.com/anas.alhelaly/) · [GitHub repository](https://github.com/a1n2a3s6/tinymac-os)

</div>

---

<div align="center">

### Build with intention.

**tinymac OS** — an open-source experiment in the next developer workstation.

[Read the roadmap](ROADMAP.md) · [Explore the docs](docs/README.md) · [Contribute](CONTRIBUTING.md)

<sub>Designed as a public engineering project. Earned through implementation.</sub>

</div>
