# Model Catalog and Lifecycle

**Status:** Future subsystem requirements.

## Model record

A model entry should include, where available:
- Display name and canonical identifier.
- Publisher and source URL.
- Version or revision and content checksum.
- Download size and storage footprint.
- License and usage restrictions.
- Supported runtime and formats.
- RAM/VRAM guidance with evidence level.
- Context limits and relevant capabilities.
- Date last verified.

## Lifecycle

Discover → inspect metadata → review license → estimate resource needs → download → verify integrity → register → use → update or remove.

## Requirements

- Never present an unknown license as permissive.
- Distinguish publisher claims from project-tested compatibility.
- Make storage locations and deletion behavior clear.
- Avoid automatic downloads without user consent.
- Provide cache and model cleanup controls.
- Preserve model provenance in diagnostics.

## Licensing warning

Model weights, code, training data, and inference services may have different terms. An open-source operating-system license does not grant rights to model assets.
