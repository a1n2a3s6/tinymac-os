# Software Supply-Chain Security

**Status:** Release requirements; full pipeline not implemented.

## Build inputs
- Pin base image and image builder versions.
- Record package repositories and resolved versions.
- Prefer immutable references for external build actions and containers.
- Review scripts executed during image composition.
- Avoid unverified binary downloads during builds.

## Provenance
For each release, publish source commit, workflow revision, base image digest, dependency inventory, build timestamp, and artifact checksums. Add signed attestations and an SBOM where practical.

## Secrets
Use narrowly scoped CI credentials. Never expose release secrets to untrusted pull-request code. Rotate credentials after suspected exposure. Keep signing keys outside Git and routine build logs.

## Dependency review
Document purpose, maintainer health, license, security history, update strategy, and removal path.

No public image should be labeled a supported release until artifact integrity and provenance can be independently verified.
