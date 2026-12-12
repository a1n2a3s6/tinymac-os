# System Image Workspace

**Status:** Not implemented. No image definition or bootable artifact exists yet.

This directory is reserved for the declarative operating-system image definition after the platform prototype is validated.

## Planned contents
- Pinned base image reference.
- Declarative package and layer definitions.
- Build metadata and provenance inputs.
- Image-specific configuration.
- Documentation for exact build commands.

## Rules
Do not add a manifest that has not been tested by the selected builder. Do not commit generated ISO files, secrets, local caches, or machine-specific state. The first implementation must include a reproducible build and VM smoke-test workflow.
