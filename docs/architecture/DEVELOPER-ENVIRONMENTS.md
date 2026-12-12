# Developer Environment Architecture

**Status:** Design proposal.

## Goals

- Keep the operating-system base maintainable.
- Make project dependencies reproducible.
- Avoid conflicting global language runtimes.
- Support containers and hardware access deliberately.
- Make environment setup inspectable in version control.

## Proposed hierarchy

```text
Host deployment
  ├── Desktop and platform services
  ├── User-level applications
  └── Project workspace
       ├── Environment definition
       ├── Language/runtime versions
       ├── Dependencies
       ├── Build/test commands
       └── Optional services and accelerators
```

## Requirements

- Project environment definitions should be portable where possible.
- Secrets must be injected at runtime, never baked into images.
- GPU/device access must be opt-in and documented.
- Build caches must have predictable locations and cleanup controls.
- Host integration should be minimal and reviewable.
- Reproducibility claims must identify external dependencies that remain mutable.

## Prototype

Choose one language ecosystem and create a small sample application. Test creation, rebuild, offline behavior where applicable, cleanup, and migration to a second machine. Expand only after this path is reliable.
