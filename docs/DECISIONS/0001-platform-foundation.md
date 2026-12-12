# ADR 0001: Initial Platform Foundation

- **Status:** Proposed for prototype validation
- **Date:** 2026-12-12
- **Decision owners:** Project maintainers
- **Scope:** Base distribution, desktop, image composition, and AI runtime direction

## Context

tinymac OS needs a maintainable Linux foundation that supports a modern desktop, predictable system updates, reproducible images, and a developer-first user experience.

The project does not intend to maintain a kernel, package manager, or complete distribution infrastructure from scratch.

## Decision

Use the following as the initial prototype direction:

| Area | Candidate | Reason |
|---|---|---|
| Base | Fedora Atomic family; Kinoite is the leading candidate | Image-based desktop model and KDE foundation |
| Image composition | BlueBuild-style declarative configuration | Versioned and repeatable image composition |
| Desktop | KDE Plasma | Mature desktop with customization and upstream ecosystem |
| Display | Wayland-first | Modern display stack, subject to hardware validation |
| Custom UI | Qt / QML | Native fit for selected custom components |
| Local inference | Evaluate llama.cpp and Ollama | Established local inference options with different trade-offs |
| Hosted inference | Provider-neutral adapters | Avoid vendor lock-in |

This is a prototype decision, not a final compatibility or support commitment.

## Alternatives considered

- **Traditional mutable distribution:** potentially simpler for some package workflows, but less aligned with the desired declarative image and rollback model.
- **Build a distribution from scratch:** rejected for the initial scope because it would create a large maintenance burden unrelated to the project's differentiating goals.
- **A fully custom desktop shell immediately:** deferred because it would add substantial engineering and accessibility work before the base platform is validated.
- **One AI provider only:** rejected because it would create unnecessary vendor lock-in and constrain user choice.

## Consequences

Positive:
- Focuses effort on integration and developer experience.
- Leverages established upstream projects.
- Creates a path toward declarative image builds and rollback.
- Keeps AI runtimes replaceable.

Trade-offs:
- Atomic/image-based workflows have a learning curve and may constrain some host-level package workflows.
- Hardware compatibility must be tested rather than assumed.
- Desktop customization must avoid unnecessary divergence from KDE upstream.
- AI runtime packaging and accelerator support will require ongoing maintenance.

## Validation required

- [ ] Build a minimal image successfully.
- [ ] Boot in a UEFI virtual machine.
- [ ] Verify update and rollback behavior.
- [ ] Test the chosen desktop session.
- [ ] Evaluate image builder maintenance and license.
- [ ] Review runtime packaging and license obligations.
- [ ] Test representative Intel, AMD, and NVIDIA hardware where available.

## Revisit when

Revisit this decision if the prototype cannot meet reproducibility, hardware compatibility, maintenance, security, or developer-workflow requirements.
