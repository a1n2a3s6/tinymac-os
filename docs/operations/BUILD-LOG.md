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
