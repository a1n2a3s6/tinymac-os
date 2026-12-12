# Testing Strategy

**Status:** Test architecture; OS integration tests not implemented.

## Test pyramid
1. Static checks: formatting, YAML, Markdown links, SVG validity, policy checks.
2. Unit tests: scripts, parsers, adapters, permission decisions.
3. Build tests: reproducible image composition and dependency resolution.
4. VM integration: boot, login, network, display, update, rollback.
5. Hardware validation: graphics, Wi-Fi, audio, suspend, accelerators.
6. Release qualification: provenance, checksums, signatures, recovery.

## Requirements
- Tests are repeatable and documented.
- Failures preserve useful logs without secrets.
- Hardware tests record device and driver details.
- Destructive tests use disposable environments.
- VM success does not imply physical GPU support.
- Release gates are automated where practical.

## Current CI
The documentation workflow validates local Markdown targets and SVG/XML assets. It does not build an OS image or validate runtime behavior.

## Future CI security
Use least-privilege workflow permissions, pin external actions to reviewed immutable references where practical, avoid secrets in untrusted pull-request jobs, and separate release credentials from routine CI.
