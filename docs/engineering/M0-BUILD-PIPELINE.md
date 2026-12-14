# M0 Build Pipeline

**Status:** Recipe schema and documentation CI pass. The first corrected non-publishing OCI composition completed successfully in GitHub Actions. Buildx retained the image only in runner cache, so no durable archive or published image exists yet. A follow-up workflow is exporting and validating an OCI archive. No bootable tinymac OS release has been produced.

## Purpose

Build tinymac OS as a project-owned operating-system image from declarative source in this repository. The upstream desktop image is a build foundation only; the tinymac package set, system defaults, services, security policy, developer experience, and AI integration remain project responsibilities.

## Initial image definition

The first recipe lives at `recipes/recipe.yml`.

- Image name: `tinymac-os`
- Initial base: BlueBuild Fedora Kinoite base image
- Image channel: `latest`, currently listed by the upstream catalog as Fedora 44. The upstream `gts` channel currently tracks Fedora 43.
- Initial composition: signing module only; no additional user-facing packages or services yet

The upstream channel is a moving tag, not an immutable reproducibility pin. The successful CI build resolved the base to `sha256:429bac01000220e2e9dd18ac9e48ee008dadb0f4724b91e4c6d7c022b8ae0484`. This is useful build evidence, but the recipe still selects a moving tag. Decide on a digest-pinning/update policy before calling the build fully reproducible.

The recipe deliberately does not claim a hardware architecture before the reference machine's CPU architecture is confirmed. The first target is expected to be x86_64 if the host hardware reports an x86-64 processor.

This is intentionally a minimal composition baseline. Do not add packages merely because they are common on developer desktops. Every always-on service and base-image addition must have a documented purpose, resource cost, security impact, and removal/recovery behavior.

## Build-host strategy

The maintainer's current development computer runs Windows with 8 GB RAM and integrated graphics. The local machine should be used for editing, source control, static checks, and reviewing build logs—not for resource-heavy image composition by default.

Use GitHub Actions as the first remote image-build environment. The `oci-build-validation.yml` workflow is deliberately build-only:

- Pull requests and manual dispatches build from a clean checkout.
- The runner generates an encrypted temporary Cosign key with a random password.
- The workflow masks the password and every line of the private key before the BlueBuild composite action runs.
- The BlueBuild action receives the GitHub token for authenticated registry reads.
- The action is explicitly configured with `push: false`.
- Workflow permissions are limited to `contents: read` and `packages: read`; there is no package-write or OIDC-token permission.
- Checkout does not persist its GitHub credential in the working tree.

This stage must not publish an image. A separate protected publication workflow must be designed after a persistent signing key, public verification key, GHCR write permissions, and release policy are configured. Never store signing private keys in the repository or expose them to untrusted pull-request code.

## First build failure and diagnosis

The first OCI validation run reached BlueBuild successfully and validated the recipe, then failed while retrieving the base-image manifest:

`Not authorized: https://ghcr.io/v2/blue-build/base-images/fedora-kinoite/manifests/gts`

The action's logs showed an empty registry password/token (`BB_PASSWORD` / `GH_TOKEN`). The next workflow revision passes `github.token` through the documented `registry_token` input and grants only `packages: read` for the build job.

The same run also showed that the upstream channel assumption was stale: the current BlueBuild Base Images catalog lists Fedora 44 as `latest` and Fedora 43 as `gts`. The recipe now selects `latest`. This is a moving channel; the resolved digest must be captured before reproducibility can be claimed.

The first run also printed unmasked ephemeral key material in the composite action's environment dump. It was a runner-generated key, not a persistent project credential, and the workflow had `push: false`; nevertheless, the workflow is being hardened to encrypt it with a random one-run password and mask its contents before invoking the action. No persistent signing key was exposed because none exists or is configured.

- [First OCI build attempt — failed at upstream registry authentication](https://github.com/a1n2a3s6/tinymac-os/actions/runs/49021770378)
- [Upstream BlueBuild Base Images catalog](https://github.com/blue-build/base-images#images)
- [BlueBuild GitHub Action input reference](https://blue-build.org/reference/github-action/)

## First successful composition

[Run #49022264696](https://github.com/a1n2a3s6/tinymac-os/actions/runs/49022264696) completed successfully with `push: false`. The log resolved the base image to `ghcr.io/blue-build/base-images/fedora-kinoite@sha256:429bac01000220e2e9dd18ac9e48ee008dadb0f4724b91e4c6d7c022b8ae0484` and generated local image tags. Buildx warned that no output was specified, so the result remained in the runner's build cache. This proves image composition only; it does not provide a durable image, a registry digest, or a bootable system.

The follow-up [run #49022703585](https://github.com/a1n2a3s6/tinymac-os/actions/runs/49022703585) adds BlueBuild's `--archive` output, OCI archive structure checks, SHA-256 checksums, build metadata, and a short-retention artifact upload. It remains non-publishing.

## M0 sequence

1. Validate the recipe against the official BlueBuild recipe schema.
2. Confirm the selected upstream base-image channel from the upstream catalog.
3. Complete the non-publishing OCI composition in GitHub Actions. **Passed in run #49022264696.**
4. Export and validate a durable OCI archive; record its OCI manifest digest and archive checksum.
5. Generate and inspect SBOM/provenance where supported.
6. Configure persistent signing and least-privilege GHCR publication on a protected branch.
7. Establish a documented bootable-artifact path (ISO or supported installation media) from the project image.
8. Boot the project artifact on dedicated physical hardware without overwriting an existing operating system.
9. Test boot, display, input, networking, audio, storage visibility, update, and rollback.
10. Publish no compatibility claim until the test is repeatable and recorded.

## Acceptance criteria

- Recipe schema validation passes.
- CI can validate the recipe from a clean checkout.
- CI builds the image from a clean checkout without publishing from pull-request workflows.
- The resolved base and output image digests are recorded.
- Image signing and publication are configured without committing secrets.
- The exact image digest and source revision are recorded for published builds.
- A project-generated bootable artifact reaches a usable desktop on a documented test machine.
- Update and rollback behavior is demonstrated and documented.
- No destructive installation is required for the first hardware proof.

## Not in scope yet

- Custom desktop shell or compositor.
- AI agent with privileged host access.
- Local-model runtime installed by default.
- Performance claims or minimum hardware claims.
- Automatic partitioning or installation to a user's internal disk.

These are subsequent engineering milestones, not implied features of the first image.
