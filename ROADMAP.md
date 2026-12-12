# Roadmap

This roadmap is intentionally milestone-based. Dates will be added only when the project has enough implementation capacity to make them meaningful.

## Current phase — Foundation

**Goal:** establish a clear product direction, transparent engineering process, and a maintainable public repository.

- [x] Public repository created.
- [x] Project overview and principles documented.
- [x] Initial architecture and security boundaries described.
- [x] Contribution, security, and licensing guidance published.
- [x] Add the initial declarative image recipe on the M0 implementation branch.
- [x] Confirm the upstream Fedora Kinoite `latest` channel currently tracks Fedora 44; `gts` tracks Fedora 43.
- [x] Add a least-privilege, non-publishing OCI build-validation workflow (first run reached GHCR and failed authentication; corrected retry currently running).
- [ ] Validate the proposed base distribution and image-building workflow.
- [ ] Create the first reproducible development environment.
- [ ] Record initial hardware test targets.

## M0 — Technical validation

**Goal:** prove that the selected platform can produce a repeatable, bootable prototype before adding custom desktop or AI features.

Deliverables:
- Minimal declarative image definition. **Initial recipe and schema workflow added in draft PR #2; schema validation passed. A non-publishing OCI build workflow has been added; its first execution failed at upstream registry authentication; the corrected retry is currently running.**
- Successful image build in CI or a documented local environment.
- Successful boot in a virtual machine.
- Basic network, storage, display, and input validation.
- Update and rollback experiment.
- Build instructions tested by someone other than the author.

Current implementation: [Draft PR #2](https://github.com/a1n2a3s6/tinymac-os/pull/2). See the [M0 build log](docs/operations/BUILD-LOG.md). The OCI build, boot, update, and rollback gates remain open; the milestone is not complete.

Exit criteria:
- Build inputs and versions are recorded.
- The same documented process can reproduce the image.
- Known limitations and recovery steps are published.
- No unsupported performance or compatibility claims are made.

## M1 — Developer workstation prototype

**Goal:** create a useful developer baseline without turning the base image into a bundle of every available tool.

Deliverables:
- Minimal base package manifest.
- Optional developer profile.
- Git, terminal, shell, and core language-tooling strategy.
- Container workflow.
- Storage and update behavior documentation.

Exit criteria:
- A clean install can be configured from documented steps.
- Optional developer tools can be added without silently expanding the base.
- A basic sample project can be built in the documented environment.

## M2 — Desktop prototype

**Goal:** validate the desktop experience and the maintenance cost of customization.

Deliverables:
- KDE Plasma configuration prototype.
- Wayland session validation on selected test hardware.
- Keyboard-first navigation and accessibility review.
- Settings and system-status design.
- Theme and visual asset attribution.

Exit criteria:
- Desktop starts reliably on the supported test matrix.
- Core settings remain usable without network access.
- The visual layer does not depend on proprietary or unlicensed assets.

## M3 — AI integration prototype

**Goal:** make AI workflows useful while keeping user control and privacy explicit.

Deliverables:
- Provider-neutral configuration model.
- At least one hosted provider adapter.
- At least one local inference path where hardware permits.
- Model metadata and license display.
- Explicit cloud/local selection and data-flow documentation.
- Safe preview and confirmation for any system-changing action.

Exit criteria:
- Provider credentials are stored using an appropriate secret mechanism.
- Cloud transmission is visible and user initiated.
- Local mode can be verified to avoid sending prompt content to a hosted provider.
- AI features can be disabled without breaking the desktop.

## M4 — Experimental alpha image

**Goal:** publish an installable image for controlled testing.

Deliverables:
- Reproducible image pipeline.
- Release notes, checksums, and verification instructions.
- Known-issues list and recovery guide.
- Dependency and license inventory.
- Initial hardware compatibility matrix.
- Vulnerability reporting and update process.

Exit criteria:
- The image boots on the stated test targets.
- Upgrade and rollback procedures are tested.
- No critical known issue is hidden from users.
- Release artifacts are traceable to source revisions.

## M5 — Public beta

**Goal:** establish a stable feedback and maintenance cycle.

Deliverables:
- Published support policy and hardware scope.
- Automated build and smoke-test pipeline.
- Security update process.
- Installer and first-run experience.
- Clear release cadence and deprecation policy.
- Contributor review and governance process.

Exit criteria:
- A new user can install and recover using public documentation.
- Release artifacts are signed and verifiable.
- Critical workflows have automated or documented regression tests.
- The project can maintain the supported base and its security updates.

## Explicit non-goals for the first prototype

- Replacing every Linux distribution use case.
- Writing a new kernel or package manager.
- Supporting every CPU/GPU combination from day one.
- Bundling every programming language and editor into the base image.
- Giving AI agents unrestricted administrator privileges.
- Claiming that large language models can run on low-memory devices without hardware-specific evidence.

## How roadmap changes are made

Major scope changes should be discussed publicly and recorded in an architecture decision record. Milestones may be reordered when testing reveals a dependency or unacceptable risk.
