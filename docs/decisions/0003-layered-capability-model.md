# ADR 0003: Layered Capability Model

- **Status:** Accepted as design direction; implementation pending
- **Date:** 2026-12-12
- **Decision owners:** Project maintainers

## Context
A workstation becomes difficult to maintain when every toolchain, AI runtime, model, and application is installed into the base image. Excessive modularity, however, can make setup confusing.

## Decision
Organize the platform into a stable foundation plus explicit capability layers: system foundation and desktop dependencies; optional developer profiles; optional AI capabilities; project-scoped environments and dependencies.

## Alternatives
- Large all-in-one image: rejected due to maintenance, storage, and update burden.
- Completely bare image: rejected because it shifts too much integration work to users.
- Separate distribution per profile: deferred due to maintenance cost.

## Consequences
Define dependency boundaries, test profile installation/removal, document storage impact, and prevent optional layers from silently mutating the system base.

## Revisit
After the first image prototype demonstrates the practical cost of optional layers.
