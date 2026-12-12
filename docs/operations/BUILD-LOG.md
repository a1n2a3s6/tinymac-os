# M0 Build Log

This log records implementation changes and test evidence. It deliberately distinguishes source changes from successful builds and runtime validation.

## 2026-12-12 — First image foundation

### Repository changes

- Created branch: `m0/first-image-foundation`.
- Opened [draft PR #2](https://github.com/a1n2a3a6/tinymac-os/pull/2).
- Added `recipes/recipe.yml` with:
  - Image name: `tinymac-os`.
  - Base image: `ghcr.io/blue-build/base-images/fedora-kinoite`.
  - Explicit image version: `44`.
  - Signing module.
- Added `docs/engineering/M0-BUILD-PIPELINE.md` with build strategy, M0 sequence, acceptance criteria, and non-goals.
- Added `.github/workflows/recipe-validation.yml` to validate the recipe against the published BlueBuild recipe schema.
- Updated the README, roadmap, and project status to show the actual implementation state.

### Development environment constraint

The maintainer's current development computer is Windows with 8 GB RAM and integrated graphics. The project therefore plans to use GitHub-hosted runners for image composition and reserve the local machine for editing, source control, and log review. This is a build-host decision, not a minimum-hardware claim for tinymac OS.

### Validation state

| Check | Result |
|---|---|
| Repository files committed to implementation branch | Done |
| Draft pull request opened | Done |
| BlueBuild recipe schema workflow added | Done; execution result pending |
| BlueBuild recipe schema check passed | Not yet verified |
| Base image tag confirmed by a successful pull/build | Not yet verified |
| OCI image built | Not run |
| Image published to GHCR | Not run |
| Image signed and independently verified | Not run |
| Bootable ISO/install media produced | Not run |
| VM boot | Not run |
| Physical hardware boot | Not run |
| Update / rollback | Not run |

### Technical references

- [BlueBuild recipe reference](https://blue-build.org/reference/recipe/)
- [BlueBuild setup guide](https://blue-build.org/how-to/setup/)
- [BlueBuild GitHub Action reference](https://blue-build.org/reference/github-action/)
- [BlueBuild local build guide](https://blue-build.org/how-to/local/)

### CI feedback and correction

The first schema-validation run (workflow run #2) failed before validating the recipe because the published BlueBuild schema contains a relative reference to `module-v1.json`. The validator treated that reference as a local file path. This was a CI schema-resolution configuration issue, not evidence that the recipe itself was invalid.

The workflow was updated to set `--base-uri https://schema.blue-build.org/`, so relative schema references resolve from the schema host. The follow-up workflow run (#3) completed successfully after the base URI correction. The BlueBuild recipe schema check is now green. This validates the recipe structure only; it does not build the container image or prove that the upstream base image can be pulled.

- [Workflow run #2 — initial resolver failure](https://github.com/a1n2a3s6/tinymac-os/actions/runs/49021319253)
- [Workflow run #3 — schema validation passed](https://github.com/a1n2a3s6/tinymac-os/actions/runs/49021372229)

### Follow-up work item

- [Issue #3 — Build the first tinymac OS OCI image in CI](https://github.com/a1n2a3s6/tinymac-os/issues/3) tracks the next engineering gate.

### Next actions

1. Confirm the latest schema-validation and documentation workflow runs are green.
2. Confirm the selected base-image tag and complete a clean CI image build.
3. Configure signing material through GitHub Actions secrets; never commit private signing keys.
4. Add a controlled image publication workflow with least-privilege permissions.
5. Research and document the supported path from the OCI image to bootable installation media.
6. Boot the project-generated artifact in a disposable UEFI VM and record logs.
7. Test update and rollback, then publish a hardware compatibility report.

## Evidence policy

Only mark an item complete when a workflow run, artifact, log, test report, or reviewed code change demonstrates it. Do not convert plans into claims of shipped functionality.


## 2026-12-12 — OCI build pipeline preparation

### Latest CI evidence before this change

At commit `f7056daabb793bce71231a411d770d9228e32ada`, both existing checks completed successfully:

- [Recipe schema validation — passed](https://github.com/a1n2a3s6/tinymac-os/actions/runs/49021471189)
- [Documentation checks — passed](https://github.com/a1n2a3s6/tinymac-os/actions/runs/49021471250)

### Base-image channel correction

The upstream BlueBuild Base Images catalog currently lists Fedora Kinoite `latest` as Fedora 45 and `gts` as Fedora 44. The recipe now selects the `gts` channel rather than using `44` as a presumed tag. This is catalog evidence only; the actual pull and image build remain to be tested.

- [Upstream BlueBuild Base Images catalog](https://github.com/blue-build/base-images#images)

### OCI build validation workflow

Added `.github/workflows/oci-build-validation.yml` to run the BlueBuild GitHub Action on pull requests that change the recipe/build workflow and on manual dispatch.

Security boundaries for this first build stage:

- The runner generates a temporary Cosign key because the BlueBuild action requires a signing-key input.
- The key is not a persistent project release key and is not used to publish an image.
- The action is explicitly configured with `push: false`.
- Workflow permissions are limited to `contents: read`; there is no package-write or OIDC-token permission.
- The action skips its own checkout because the workflow must preserve the temporary signing files created on the runner.

The workflow file being committed is not evidence of a successful OCI build. The first run must complete before the build can be marked passed.

### Next actions

1. Confirm the updated recipe still passes schema validation.
2. Run and inspect the non-publishing OCI build workflow.
3. Confirm the selected base-image channel can be pulled and built successfully.
4. Configure a persistent signing key and public verification key through GitHub Actions secrets.
5. Add a separate protected publication workflow with least-privilege permissions.
6. Establish a supported bootable-artifact path from the built image.
7. Boot the project-generated artifact in a disposable UEFI VM and record logs.
8. Test update and rollback, then publish a hardware compatibility report.
