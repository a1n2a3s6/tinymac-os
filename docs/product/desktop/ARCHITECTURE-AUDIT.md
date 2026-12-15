# Desktop architecture audit

**Audit basis:** repository `main` at `cdd67f8f7753daccabad1ee0191c429ac55bfc6a`, plus M0 branch `m0/first-image-foundation`.

## Confirmed target

The M0 recipe targets `ghcr.io/blue-build/base-images/fedora-kinoite:45`. It describes upstream KDE Plasma defaults and does not install a custom shell or replace KDE components. The recipe does not explicitly pin a Plasma minor version, display protocol, display manager, or individual KDE component versions. Those values must be measured from the built candidate image rather than inferred from Fedora's release label.

## Current integration facts

- Main contains no image recipe or desktop package implementation; the recipe currently lives on the separate M0 branch.
- The M0 recipe adds command-line developer packages and an OS release marker; it does not declare a tinymac desktop package.
- ADR 0005 proposes upstream Plasma plus selective Qt/QML surfaces and rejects a full desktop fork as the default.
- Qt/QML is a candidate, not a mandatory technology choice.
- No evidence in the recipe establishes SDDM, Wayland-only operation, or a particular Plasma API compatibility level.

## Integration decision

1. Keep desktop customization out of the image recipe in this branch.
2. Ship neutral design tokens first; defer Plasma shell extensions, KWin scripts, SDDM branding, and user services until the exact candidate image can be inspected.
3. Prefer XDG desktop entries, KConfig, and documented Plasma extension points when a real component is ready.
4. Use D-Bus only through documented service interfaces.
5. Treat the actual candidate image as the compatibility oracle for Qt, Plasma, Wayland, and display-manager details.

## Open verification items

- Query installed `plasma-workspace`, `kwin`, `qt6-qtbase`, and KDE Frameworks versions inside the candidate.
- Confirm active session type and display manager from the running guest.
- Confirm Toolbox and Podman are installed and available to an unprivileged desktop user.
- Validate token contrast against KDE accessibility and high-contrast preferences before shipping a theme.
