# Architecture Index

**Status:** Target architecture, subject to prototype validation.

## System map
- [Platform strategy](PLATFORM-STRATEGY.md) — base OS and image composition.
- [System boundaries](SYSTEM-BOUNDARIES.md) — trust and responsibility boundaries.
- [Developer environments](DEVELOPER-ENVIRONMENTS.md) — toolchain and project isolation.
- [Package strategy](PACKAGE-STRATEGY.md) — base, optional, and project-scoped software.
- [Update and recovery](UPDATE-AND-RECOVERY.md) — deployment and rollback.
- [Platform component matrix](PLATFORM-COMPONENT-MATRIX.md) — candidate inventory and selection criteria.

## Architectural rules
1. Keep the core small without removing essential security or accessibility.
2. Make optional capabilities independently maintainable.
3. Prefer declarative system composition.
4. Keep provider-specific AI logic behind adapters.
5. Treat untrusted project content as data, not authority.
6. Make privileged actions explicit and auditable.
7. Record decisions and reversals in ADRs.

No OS image, desktop integration, provider adapter, or update UX is shipped yet. See [project status](../operations/PROJECT-STATUS.md).
