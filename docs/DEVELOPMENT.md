# Development Guide

> This guide describes the intended contributor workflow while implementation is being established. There is not yet a supported local build command or bootable image.

## Before implementation

- Read the [architecture](ARCHITECTURE.md), [AI strategy](AI-STRATEGY.md), [security model](SECURITY-MODEL.md), and [build plan](BUILD-PLAN.md).
- Review the [contribution guide](../CONTRIBUTING.md).
- Check existing issues and decisions before proposing a new subsystem.
- Prefer small, independently reviewable changes.

## Planned development environment

The current direction is Fedora Atomic/Kinoite with a declarative image build workflow. The exact base image, image builder version, package set, and build commands must be pinned and validated in the first implementation milestone.

Expected contributor tools may include Git, a container engine supported by the selected image builder, and the relevant Fedora/BlueBuild tooling. Do not assume a command is stable until it appears in a tested build script.

## Proposed repository layout

```text
.
├── .github/                 # Issue templates and automation
├── assets/                  # Project-owned diagrams and brand assets
├── docs/                    # Design and engineering documentation
│   └── DECISIONS/           # Architecture Decision Records
├── image/                   # Future declarative image definition
├── packages/                # Future package groups and manifests
├── scripts/                 # Future build, test, and release helpers
├── tests/                   # Future automated validation
├── CONTRIBUTING.md
├── LICENSE
├── README.md
└── ROADMAP.md
```

Directories marked future are not implemented yet.

## Engineering expectations

- Pin dependencies and external image references.
- Make builds reproducible where the toolchain permits.
- Keep privileged operations minimal and auditable.
- Separate host-level components from user-space tools.
- Document hardware assumptions and known limitations.
- Add automated checks alongside each executable subsystem.
- Never commit credentials, tokens, private keys, or personal data.

## Local validation

At this stage, validate Markdown links, Mermaid syntax where tooling is available, YAML formatting, and SVG XML well-formedness. Once executable build definitions land, this document must be updated with exact tested commands and expected outputs.
