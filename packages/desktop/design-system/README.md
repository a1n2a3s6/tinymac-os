# tinymac design system — foundation tokens

This package is a reusable token layer, not a replacement Plasma theme or a complete UI. `tokens.json` is the canonical semantic inventory; `tokens.css` exposes the same roles to web-based documentation and future UI surfaces. Use the existing `assets/brand/` assets; this package does not invent a new logo.

## Visual language

- Color: semantic roles (surface, secondary text, danger) rather than literal references. Light and dark variants are first-class.
- Typography: system sans-serif by default; optional fonts require separate packaging and license review. Monospace is for code, paths, and technical identifiers.
- Spacing: a 4 px base scale with consistent increments.
- Icons: prefer the installed KDE/Breeze icon theme and standard freedesktop icon names. Do not redraw the tinymac mark.
- Windows: preserve native KDE window management, decorations, resize behavior, and shortcuts.
- Panels: prefer existing Plasma panels and widgets; avoid redundant always-on surfaces.
- Components: define hover, pressed, disabled, focus, and error states; do not communicate state by color alone.
- Responsive behavior: content-driven layouts with sensible minimum sizes; stack secondary content at narrow widths.
- Motion: short state transitions only; respect reduced-motion preferences.

## Accessibility

Preserve keyboard operation and visible focus, provide accessible names/roles/states, validate rendered contrast, and respect KDE font scaling and high-contrast settings.

## Plasma integration boundary

The M0 candidate uses Fedora Kinoite 45 and upstream KDE Plasma defaults. Its recipe does not pin a Plasma minor version, display manager, or Wayland/X11 session. This package therefore does not ship a Plasma theme, shell extension, KWin script, or user-session service yet. Integration must be tested against the exact candidate image.
