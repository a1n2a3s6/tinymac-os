# ADR 0002: AI execution model

- **Status:** Accepted as a product direction; implementation pending
- **Date:** 2026-12-12
- **Decision owners:** Project maintainers

## Context

AI workloads vary widely. Some users have capable local accelerators; others have limited memory or no compatible GPU. Hosted inference can be convenient but introduces network dependency, provider trust, cost, and data-handling considerations.

## Decision

tinymac OS will follow a **local-capable, cloud-optional** model:

1. The desktop and core operating system must remain useful when AI features are disabled or offline.
2. Local inference should be supported through documented, replaceable runtime adapters where hardware permits.
3. Hosted inference may be offered through explicit provider integrations, not as a hidden default.
4. The user must be able to understand where prompts, source code, files, and telemetry are sent.
5. Model downloads, model licenses, and hardware requirements must be visible before installation or use.
6. No single model provider should be required for the operating system to function.

## Consequences

- AI integrations should be modular and capability-detected.
- A model catalog must include license and resource metadata.
- Local model recommendations must be grounded in measured RAM/VRAM and runtime behavior.
- Provider credentials must be stored using an appropriate secret store and never in plaintext configuration.
- Network calls should be observable and controllable.

## Revisit when

The first AI integration is implemented, or when a selected runtime imposes architectural constraints that materially change this decision.
