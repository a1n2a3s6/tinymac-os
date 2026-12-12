# ADR 0006: AI Permission Boundary

- **Status:** Accepted as security direction; implementation pending
- **Date:** 2026-12-12
- **Decision owners:** Project maintainers

## Context
AI assistants can interpret untrusted content and generate commands that affect source code, credentials, or the host system.

## Decision
AI features must not receive unrestricted administrative privileges by default. Tool access is scoped, consequential actions are previewed, and privileged changes require a separate authorization path.

## Consequences
A future permission broker or equivalent enforcement mechanism must be designed and tested. Prompt instructions alone are not a security boundary. User-visible previews and confirmations must be backed by OS-level access controls.

## Revisit
Before implementing any agent that can execute commands or modify files.
