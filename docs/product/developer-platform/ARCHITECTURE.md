# Developer platform architecture

**Status:** initial implementation boundary; host integration pending.

## Layering

| Layer | Responsibility | Policy |
|---|---|---|
| Immutable base | Kernel, drivers, desktop, security, updates | Keep project runtimes out unless required by the platform |
| Common tools | Git, terminal, basic diagnostics | Small, reviewed, versioned set |
| Project environments | Language versions and dependencies | User-owned and isolated; no root for routine work |
| Specialized workloads | Containers, databases, GPU/AI workloads | Explicit opt-in and documented device access |

## First implementation: Toolbox lifecycle

`packages/developer/tinymac-dev` is a dependency-free Python CLI delegating container lifecycle to Fedora Toolbox and Podman. It does not implement its own runtime, execute arbitrary project commands, modify host package state, or run a daemon.

Supported operations: dependency discovery (`doctor`), create, list, inspect status, and remove with interactive confirmation. The optional image argument is passed as an argv element and never through a shell. User input is validated before reaching the external command.

## Why Toolbox first

The M0 candidate is Fedora Kinoite 45. Toolbox is the most direct Fedora Atomic developer-container workflow and preserves host/container separation. Distrobox remains a viable later alternative for cross-distribution profiles; introducing both abstractions now adds maintenance without demonstrated need. Flatpak remains appropriate for GUI applications, not as the primary language build environment.

## Runtime strategy

Do not install every language toolchain in the host image. Later profiles can provide tested templates for Python, Node.js, Rust, C/C++, Java, and Go inside named Toolbox environments. The current CLI does not claim those workflows are implemented.

## Current limitations

- Requires `toolbox` and `podman` installed and configured by the host.
- No image build or OS image integration is performed by this package.
- No project manifest, runtime profile, editor integration, GPU configuration, or automatic environment discovery exists yet.
- Toolbox creation may pull an image and require network access unless already cached.
