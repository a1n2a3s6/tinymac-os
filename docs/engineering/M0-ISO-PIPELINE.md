# M0 ISO Pipeline

**Status:** Workflow added; first ISO generation and boot-catalog validation are pending. No bootable ISO is claimed until the workflow passes and the artifact is tested in a UEFI virtual machine.

## Goal

Generate installation media from the repository's local BlueBuild recipe without publishing an OCI image to GHCR. This keeps the first ISO experiment independent of a public image release and reuses the M0 recipe as the single source of truth.

## Pipeline

Workflow: `.github/workflows/iso-build-validation.yml`

- Runs on recipe/workflow changes in pull requests and on manual dispatch.
- Uses a hosted Ubuntu runner with disk-space cleanup.
- Installs the pinned BlueBuild CLI v0.9.42 installer and verifies its Cosign signature against the release's public key.
- Creates one-run encrypted Cosign signing material and masks it before use.
- Authenticates read-only to GHCR for the Fedora Kinoite base image.
- Runs `bluebuild generate-iso --iso-name tinymac-os.iso recipe recipes/recipe.yml`.
- Does not publish an OCI image, ISO release, or container package.
- Validates ISO 9660 structure and the El Torito boot catalog.
- Writes a SHA-256 checksum and source/recipe metadata, then uploads a short-retention Actions artifact.

The workflow has only `contents: read` and `packages: read`. It does not receive package-write permission, an OIDC token, or persistent signing secrets. The temporary signing key is removed at the end of the build step.

## Acceptance gates

1. BlueBuild CLI signature verification passes.
2. Local recipe-to-ISO generation completes.
3. Output is a non-empty ISO 9660 image.
4. An El Torito boot catalog is present.
5. SHA-256 and source/recipe metadata are generated.
6. The ISO and validation metadata upload successfully.
7. A disposable UEFI VM boots the ISO to the installer/live environment.
8. The installer can be explored without writing to a physical disk.

Passing the workflow proves ISO generation and basic media structure only. It does not prove UEFI boot, installation, hardware compatibility, update behavior, or rollback. Those require separate VM and physical-hardware test records.

## Upstream reference

BlueBuild documents both remote-image and local-recipe ISO generation. The local-recipe path is appropriate for this non-publishing M0 experiment:

- https://blue-build.org/how-to/generate-iso/
- https://blue-build.org/how-to/local/
