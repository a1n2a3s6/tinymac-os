# Product Vision

**Status:** Product direction — evolving.

## North star

tinymac OS aims to become a coherent Linux workstation for developers working in an AI-native era: understandable at the system level, adaptable at the workflow level, and respectful of the user's time, hardware, and data.

The product should make the machine feel like a reliable creative and engineering instrument.

## The user promise

When the project matures, a user should be able to:

1. Start from a maintainable, documented Linux foundation.
2. Add a developer environment without turning the base into an unmaintainable package collection.
3. Choose local or hosted AI workflows with transparent data boundaries.
4. Understand system resource use and operational state.
5. Update with confidence and recover when an update fails.
6. Inspect the components and decisions that shape the platform.

These are product outcomes, not current capabilities.

## Product pillars

### A composed foundation
A small, dependable base with explicit layers. Minimize unnecessary always-on work, not security, accessibility, diagnostics, or hardware support.

### A useful developer surface
Project environments, language toolchains, containers, terminal workflows, and source control should be discoverable and reproducible.

### AI as an open capability
Users choose the model, provider, execution location, and permissions. The core operating system must not depend on a specific provider.

### Trust through transparency
Users should know what changes, what runs, and where their data goes. System-changing actions must be reviewable.

### Performance through measurement
Publish test methods and hardware context. Optimize real workloads rather than chasing an arbitrary "lightweight" label.

## Non-goals

- Reimplementing the Linux kernel.
- Maintaining a general-purpose package ecosystem from scratch.
- Cloning macOS or using proprietary Apple assets.
- Requiring cloud AI for core system operation.
- Shipping every possible developer tool in the base image.
- Promising support for hardware that has not been tested.
- Giving AI agents unrestricted administrative privileges.

## Product trade-offs

When goals conflict, prefer:
1. Security and recoverability over convenience shortcuts.
2. Clear user consent over invisible automation.
3. Maintainability over novelty for its own sake.
4. Reproducibility over undocumented magic.
5. Real compatibility over an inflated hardware list.
6. Modular optionality over a large mandatory base.

## Success signals

Early success is not download count. It is a repeatable image build, a trustworthy update/recovery path, clear documentation, external contributors able to reproduce the process, and a developer workflow that solves a real problem.
