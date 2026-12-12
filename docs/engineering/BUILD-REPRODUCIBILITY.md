# Build Reproducibility

**Status:** Requirements; image pipeline not implemented.

## Objective
A contributor should be able to reproduce an image from documented source and understand which inputs influence the result.

## Inputs to record
- Repository commit and dirty-tree state.
- Base image reference and digest.
- Image builder and host tool versions.
- Package repositories and resolved package versions.
- Build arguments and environment variables.
- External container/image digests.
- Architecture and build host details.

## Reproducibility levels
1. **Repeatable process:** same documented steps can be run again.
2. **Pinned inputs:** external inputs are versioned or digest-pinned.
3. **Deterministic output:** equivalent inputs produce identical or explainably equivalent artifacts.

Do not claim bit-for-bit reproducibility until it is measured.

## Build hygiene
Do not embed credentials, user-specific files, machine identifiers, or private model data. Keep build caches outside tracked source. Generate provenance and checksums for release artifacts.
