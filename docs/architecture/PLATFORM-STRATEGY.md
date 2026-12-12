# Platform Strategy

**Status:** Candidate direction — prototype validation required.

## Current hypothesis

Use an established Fedora Atomic-family desktop as the foundation, with Kinoite as the leading candidate for a KDE Plasma experience. Evaluate a declarative image composition workflow such as BlueBuild.

The project should invest in integration and user experience rather than maintaining a distribution base from scratch.

## Evaluation criteria

| Criterion | Questions |
|---|---|
| Lifecycle | Is the base maintained with a predictable security/update cadence? |
| Image composition | Can changes be declared, reviewed, and reproduced? |
| Rollback | Can a failed deployment be recovered reliably? |
| Hardware | Are required drivers, firmware, Wi-Fi, audio, and GPU paths available? |
| Desktop | Does Plasma/Wayland meet target accessibility and workflow needs? |
| AI | Can local runtimes use supported accelerators without destabilizing the base? |
| Licensing | Are redistribution and trademark obligations understood? |
| Maintenance | Can a small contributor team keep the image current? |

## Why not build from scratch?

A new distribution base would multiply work across boot, package management, security updates, hardware enablement, and release engineering. That is not the product differentiator.

## Prototype gates

Before finalizing the base:
- Build an unmodified reference image.
- Boot it in a UEFI virtual machine.
- Validate update and rollback.
- Test target graphics and network hardware.
- Review image builder maintenance and license.
- Record exact versions and build inputs in an ADR.

## Revisit conditions

Change the platform choice if security lifecycle, hardware coverage, reproducibility, or maintenance cost fails the prototype requirements. Avoid switching based only on preference or social-media trends.
