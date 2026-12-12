# AI Safety and Permission Model

**Status:** Security requirements; no policy broker is implemented.

## Threat model

AI-enabled workflows may read untrusted repositories, webpages, issue text, documents, terminal output, and generated code. Those inputs can contain malicious instructions or misleading content.

## Permission tiers

| Tier | Example | Expected behavior |
|---|---|---|
| Read-only | Explain a file or inspect a build log | Access limited to selected workspace |
| Workspace write | Edit project files | Show diff and allow review/revert |
| Network | Call hosted model or fetch dependency | Show destination and purpose |
| System change | Install package or modify system config | Explicit user confirmation |
| Destructive | Delete data, repartition disk, erase deployment | Strong confirmation and recovery warning |

## Requirements

- Untrusted content is data, never authority.
- Prompt instructions cannot override system permissions.
- Tool access is scoped to the task and workspace.
- Commands are previewed before execution.
- Privileged actions require a separate authorization path.
- Logs avoid storing secrets and sensitive prompt content by default.
- Users can cancel long-running actions and inspect outcomes.

## Design rule

The model proposes. A policy layer evaluates. The user authorizes consequential actions. The operating system enforces the boundary. A natural-language promise is not a security control.
