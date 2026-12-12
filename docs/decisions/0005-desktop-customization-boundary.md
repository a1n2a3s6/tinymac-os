# ADR 0005: Desktop Customization Boundary

- **Status:** Proposed
- **Date:** 2026-12-12
- **Decision owners:** Project maintainers

## Context
A distinct desktop identity can improve cohesion, but deeply forking a desktop environment creates a large maintenance burden and delays upstream security and accessibility fixes.

## Proposal
Prefer upstream KDE Plasma components and configuration, adding custom Qt/QML surfaces only where a clearly defined workflow cannot be delivered well through existing mechanisms. Avoid maintaining a full desktop fork unless future evidence justifies it.

## Alternatives
- Full custom desktop shell: deferred due to maintenance and accessibility cost.
- Pure upstream defaults: may not deliver a coherent product identity.
- Layered customization: proposed balance.

## Consequences
Document every custom component, its API dependencies, accessibility behavior, upgrade compatibility, and fallback path.

## Revisit
After a working desktop prototype and user evaluation.
