# Release Engineering

**Status:** Future process; no distributable OS artifact exists.

## Possible channels
- Experimental: early contributor builds, no stability promise.
- Alpha: feature validation with known limitations.
- Beta: broader testing against a published support matrix.
- Stable: only after maintenance, security, recovery, and compatibility gates pass.

Do not create a channel until artifacts exist and maintainers can support it.

## Required metadata
Version and source commit; base image and dependency revisions; build workflow; checksums and signatures; SBOM; hardware tested; known limitations; install/update/rollback/recovery instructions; security advisories.

## Release gates
A candidate must build reproducibly, boot in a VM, pass smoke tests, demonstrate update/recovery behavior, pass license review, and have a clear incident contact.

Publish SHA-256 checksums and verification instructions. Keep signing keys outside Git.
