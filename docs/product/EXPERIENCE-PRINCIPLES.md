# Experience Principles

**Status:** Design principles for future UI and interaction work.

## 1. Quiet by default
The desktop should not compete with the user's work. Motion, alerts, badges, and system prompts need a reason to exist.

## 2. Progressive capability
Show a clear basic path first. Advanced controls should be available without overwhelming new users.

## 3. Explain system state
When the system is updating, indexing, downloading a model, or using an accelerator, show what is happening and why.

## 4. Make AI boundaries visible
Distinguish local inference from hosted requests. Show the selected provider, permissions, and data movement at the point of use.

## 5. Reversible by design
Prefer previews, diffs, checkpoints, and rollback for system-level changes.

## 6. Keyboard is a first-class input
Core navigation and developer workflows should be usable without a mouse. Shortcuts must be discoverable and remappable where practical.

## 7. Accessibility is not a theme
Support assistive technologies, contrast, scaling, focus order, and reduced motion as engineering requirements.

## 8. Consistency beats novelty
Use a coherent design system. Custom UI is justified only when it improves a real workflow or system capability.

## Review checklist

- Is the purpose of this screen or interaction clear?
- Does it expose a meaningful choice or hide one?
- Can the user understand the consequences?
- Is there a keyboard path?
- Does it respect reduced-motion and scaling preferences?
- Is the state recoverable after interruption?
