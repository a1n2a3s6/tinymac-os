# Test Workspace

**Status:** Operating-system integration tests are not implemented.

Future tests will be grouped by scope:
- Unit tests for scripts, configuration, and adapters.
- Build tests for image composition.
- VM smoke tests for boot, login, networking, updates, and rollback.
- Hardware tests for graphics, Wi-Fi, audio, suspend, and accelerators.
- Release qualification for provenance, integrity, and recovery.

Tests that can modify disks, deployments, or firmware must run in disposable environments. See [testing strategy](../docs/engineering/TESTING-STRATEGY.md).
