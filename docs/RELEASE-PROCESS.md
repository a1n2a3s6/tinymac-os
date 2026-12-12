# Release Process

> Release engineering is not implemented yet. This document defines the intended controls before distributing system images.

## Release gates

A release candidate should not be published until:

1. The image build is reproducible from a reviewed source revision.
2. Automated checks pass.
3. The image boots in a virtual machine.
4. Installation, first boot, update, and recovery paths are tested.
5. Security and third-party license inventories are reviewed.
6. Known issues and hardware limitations are documented.
7. Release artifacts have checksums and verifiable signatures.

## Artifact integrity

Each release should publish:
- Version and source commit.
- Build environment and image definition revision.
- SHA-256 checksums.
- Signature and verification instructions.
- SBOM or component inventory where practical.
- Release notes and known limitations.

## Versioning

The project will use semantic versioning for stable interfaces and release labels, with pre-1.0 versions allowed to change incompatibly. Image build identifiers should also identify the source revision.

## Rollback and incident handling

A release must have a documented recovery path. If a serious issue is found, maintainers should publish an advisory, identify affected artifacts, explain mitigation, and replace or withdraw downloads where appropriate.
