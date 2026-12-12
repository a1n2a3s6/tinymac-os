# Documentation Atlas

Welcome to the tinymac OS engineering knowledge base.

This documentation is organized around four questions: **why are we building this, how should it work, how will we prove it works, and how will we maintain it safely?**

## Start by role

| If you are... | Start with |
|---|---|
| New to the project | [Product vision](product/PRODUCT-VISION.md), [project status](operations/PROJECT-STATUS.md) |
| Reviewing architecture | [Architecture index](architecture/README.md), [decision records](decisions/README.md) |
| Building the first image | [Build plan](BUILD-PLAN.md), [platform strategy](architecture/PLATFORM-STRATEGY.md) |
| Working on AI | [AI index](ai/README.md) |
| Reviewing security | [Threat model](security/THREAT-MODEL.md), [AI safety](ai/AI-SAFETY.md) |
| Testing hardware | [Hardware compatibility](engineering/HARDWARE-COMPATIBILITY.md), [validation matrix](engineering/VALIDATION-MATRIX.md) |
| Improving quality | [Test strategy](engineering/TESTING-STRATEGY.md), [performance methodology](engineering/PERFORMANCE-METHODOLOGY.md) |
| Preparing a release | [Release engineering](operations/RELEASE-ENGINEERING.md) |
| Contributing | [Contribution guide](../CONTRIBUTING.md), [governance](../GOVERNANCE.md) |

## Documentation areas

- [Product](product/README.md) — vision, audiences, principles, workflows.
- [Architecture](architecture/README.md) — system layers, platform strategy, boundaries.
- [AI](ai/README.md) — execution paths, model lifecycle, privacy, safety.
- [Engineering](engineering/README.md) — hardware, performance, testing, reproducibility.
- [Security](security/README.md) — threats, supply chain, incident handling.
- [Operations](operations/README.md) — status, release, support, lifecycle.
- [Decisions](decisions/README.md) — durable records of important technical choices.

## Status language
- **Implemented** — code exists in the repository.
- **Tested** — a documented test has been run and evidence is available.
- **Planned** — approved direction, not implemented.
- **Under evaluation** — alternatives are being compared.
- **Deferred** — intentionally postponed.
- **Not supported** — explicitly outside current project scope.

A design document is not evidence of implementation. Every document must state its status and change when reality changes.

## Documentation rules
1. Prefer precise claims over marketing language.
2. Include assumptions, trade-offs, risks, and unresolved questions.
3. Link decisions to the relevant ADR.
4. Include test evidence for claims about behavior.
5. Keep commands synchronized with tested tooling.
6. Explain privacy and licensing implications of external services and assets.
7. Use diagrams to clarify boundaries, not decorate uncertainty.
