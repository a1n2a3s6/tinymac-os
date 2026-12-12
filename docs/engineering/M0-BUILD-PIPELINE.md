# M0 Build Pipeline

**Status:** Initial image recipe and schema validation are in place. OCI build validation is being added; no bootable tinymac OS release has been produced yet.

## Purpose

Build tinymac OS as a project-owned operating-system image from declarative source in this repository. The upstream desktop image is a build foundation only; the tinymac package set, system defaults, services, security policy, developer experience, and AI integration remain project responsibilities.

## Initial image definition

The first recipe lives at `recipes/recipe.yml`.

- Image name: `tinymac-os`
- Initial base: BlueBuild Fedora Kinoite base image
- Image channel: `gts`, which the upstream BlueBuild Base Images catalog currently identifies as Fedora 44. The upstream `latest` channel currently tracks Fedora 45.
- Initial composition: signing module only; no additional user-facing packages or services yet

The recipe deliberately does not claim a hardware architecture before the reference machine's CPU architecture is confirmed. The first target is expected to be x86_64 if the host hardware reports an x86-64 processor.

This is intentionally a minimal composition baseline. Do not add packages merely because they are common on developer desktops. Every always-on service and base-image addition must have a documented purpose, resource cost, security impact, and removal/recovery behavior.

## Build-host strategy

The maintainer's current development computer runs Windows with 8 GB RAM and integrated graphics. The local machine should be used for editing, source control, static checks, and reviewing build logs—not for resource-heavy image composition by default.

Use GitHub Actions as the first remote image-build environment. The `oci-build-validation.yml` workflow is deliberately build-only:

- Pull requests and manual dispatches build from a clean checkout.
- The runner generates a temporary Cosign key for the build; the key is not a project release credential.
- The BlueBuild action is explicitly configured with `push: false`.
- The workflow has only `contents: read`; it does not receive package-write or OIDC-token permissions.
- No persistent signing secret or registry credential is required for this validation stage.

This proves that the recipe can be composed without publishing an image. A separate protected publication workflow must be designed after a persistent signing key, public verification key, GHCR permissions, and release policy are configured. Never store signing private keys in the repository or expose them to untrusted pull-request code.

## M0 sequence

1. Validate the recipe against the official BlueBuild recipe schema.
2. Confirm the selected upstream base-image channel from the upstream catalog.
3. Run a clean, non-publishing OCI build in GitHub Actions.
4. Configure persistent signing and least-privilege GHCR publication on a protected branch.
5. Record the image reference, immutable digest, source commit, base-image digest, build logs, and software bill of materials where available.
6. Establish a documented bootable-artifact path (ISO or supported installation media) from the project image.
7. Boot the project artifact on dedicated physical hardware without overwriting an existing operating system.
8. Test boot, display, input, networking, audio, storage visibility, update, and rollback.
9. Publish no compatibility claim until the test is repeatable and recorded.

## Acceptance criteria

- Recipe schema validation passes.
- CI can validate the recipe from a clean checkout.
- CI builds the image from a clean checkout without publishing from pull-request workflows.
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
