# M0 Build Log

> **Current evidence snapshot (2026-12-14):** OCI archive export and SPDX/CycloneDX SBOM generation passed in [run #49380816256](https://github.com/a1n2a3s6/tinymac-os/actions/runs/49380816256). ISO generation passed in [run #49380816182](https://github.com/a1n2a3s6/tinymac-os/actions/runs/49380816182), but its upload was skipped because the boot-catalog validator used the wrong xorriso output pattern. The report contains BIOS and UEFI entries. The validator and base-image digest guard have been corrected in the latest draft-branch revision; rerun and VM usability proof are still pending.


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


## 2026-12-12 — First OCI build failure and pipeline hardening

### First OCI build result

- [Run #49021770378](https://github.com/a1n2a3s6/tinymac-os/actions/runs/49021770378) completed with **failure**.
- The BlueBuild CLI validated and deserialized `recipes/recipe.yml` successfully.
- The build then failed to pull `ghcr.io/blue-build/base-images/fedora-kinoite:gts` with an HTTP authorization error from GHCR.
- The action environment showed that its registry token/password inputs were empty. The workflow is updated to pass `github.token` using the documented `registry_token` input and grant only `packages: read`.

### Corrected upstream channel

The current upstream BlueBuild Base Images README lists Fedora Kinoite `latest` as Fedora 44 and `gts` as Fedora 43. The recipe now uses `latest`. This is a moving channel; the resolved digest must be captured and an explicit digest-update policy established before claiming reproducible base inputs.

- [Upstream catalog](https://github.com/blue-build/base-images#images)

### Signing-material log hygiene

The first run's composite-action environment dump included the runner-generated temporary Cosign private-key text because the key had not been registered for log masking. This key was generated for one CI run only, the workflow used `push: false`, and no persistent project signing key or registry write token was used. Nevertheless, log hygiene is being hardened:

- Generate a random per-run password and encrypt the ephemeral Cosign key.
- Register the password and each private-key line with GitHub Actions masking before passing the key to the action.
- Keep the key in runner-local environment only; do not commit it or create repository secrets.
- Keep the validation workflow non-publishing.

### Corrective workflow change

The OCI workflow now:
- passes `github.token` through BlueBuild's documented `registry_token` input;
- grants `contents: read` and `packages: read` only;
- keeps `push: false`;
- disables persisted checkout credentials;
- masks the ephemeral key and password before the BlueBuild action runs.

### Current status

Recipe schema and documentation CI passed on the prior revision. The corrected OCI workflow has been added but its retry has not yet been verified. No image has been built or published successfully, and no bootable artifact exists.

### Next actions

1. Run the corrected non-publishing OCI workflow and inspect its full logs.
2. If the base manifest is accessible, finish the build and capture immutable digests.
3. If registry authentication still fails, test public anonymous manifest access separately and inspect package visibility rather than adding broader permissions.
4. Generate SBOM/provenance if supported by the build toolchain.
5. Only after successful build, design protected signed GHCR publication.
6. Research and test the supported ISO path in a disposable UEFI environment.


## 2026-12-12 — First successful OCI image composition

### Verified result

- [OCI build validation run #49022264696](https://github.com/a1n2a3s6/tinymac-os/actions/runs/49022264696) completed successfully on commit `9fba4ea90d89fd0c66394aa903d4cc59d92a7e33`.
- The BlueBuild action completed the image build with `push: false`.
- The build log records the resolved base image as `ghcr.io/blue-build/base-images/fedora-kinoite@sha256:429bac01000220e2e9dd18ac9e48ee008dadb0f4724b91e4c6d7c022b8ae0484`.
- BlueBuild generated the local image references `ghcr.io/a1n2a3s6/tinymac-os:pr-2-45` and `ghcr.io/a1n2a3s6/tinymac-os:1a17048-45`.

### Important limitation

The Buildx log explicitly warned that no output was specified and that the build result would remain only in the runner's build cache. The run therefore proves that the recipe can be composed into an image in CI, but it did **not** leave a durable OCI archive, publish an image, or provide a registry image digest. The generated references above were not pushed.

### Follow-up: durable OCI archive

The validation workflow was extended to use BlueBuild CLI's archive output, validate the OCI archive structure, calculate a SHA-256 checksum, write build metadata, and upload the archive as a short-retention Actions artifact. This remains non-publishing and retains read-only package permissions.

- [OCI archive export run #49022703585](https://github.com/a1n2a3s6/tinymac-os/actions/runs/49022703585) — in progress at the time of this entry.
- Workflow change: commit `3051435d05853d2eaedfb2f7b7d20c79f37abe29`.

### Other CI evidence

- [Recipe schema validation #49022703591](https://github.com/a1n2a3s6/tinymac-os/actions/runs/49022703591) — passed.
- [Documentation checks #49022703606](https://github.com/a1n2a3s6/tinymac-os/actions/runs/49022703606) — passed.

### Still not completed

- No OCI image has been published to GHCR.
- No durable OCI archive has yet been confirmed or uploaded.
- No project release signing key or public verification key has been configured.
- No SBOM/provenance attestation has been produced for a project artifact.
- No ISO or installer has been produced.
- No VM boot, physical-hardware boot, update test, or rollback test has been completed.

### Next actions

1. Complete and inspect the OCI archive export run.
2. Record the OCI manifest digest and archive checksum from the actual artifact.
3. Generate and inspect an SBOM for the archive.
4. Design protected signed publication only after the artifact is validated.
5. Generate a bootable ISO and test it in a disposable UEFI VM.
6. Test update and rollback before any physical installation attempt.


## 2026-12-14 — OCI/SBOM success, ISO validator correction, and UEFI smoke capture

### Verified before this revision

- [OCI archive + SBOM run #49380816256](https://github.com/a1n2a3s6/tinymac-os/actions/runs/49380816256) completed successfully. It exported an OCI archive, validated the OCI layout and manifest index, generated SPDX and CycloneDX SBOMs, checked their files, and uploaded the artifact.
- [ISO run #49380816182](https://github.com/a1n2a3s6/tinymac-os/actions/runs/49380816182) successfully generated a 5.2 GB ISO.
- The ISO log's xorriso report explicitly lists an El Torito BIOS boot image and an El Torito UEFI boot image. The job failed because the validator searched for a number on the `El Torito images:` header line, while xorriso prints the entries on following `El Torito boot img :` lines. This was a validator false-negative, not evidence that the catalog was absent.
- The ISO upload step was skipped because validation exited early. No downloadable ISO artifact was produced by that run.
- No usable live desktop, installer, update, rollback, or physical-hardware test has yet been demonstrated.

### Corrective changes in this revision

- The ISO validator now checks for both explicit BIOS and UEFI `El Torito boot img` entries.
- The ISO artifact includes the boot-catalog report, file-type report, checksum, and build metadata.
- A reviewed Fedora Kinoite version/digest lock was added. OCI and ISO workflows resolve the tag with Skopeo and fail closed if the resolved manifest digest differs from the lock.
- The recipe now names the tested Fedora 45 version tag rather than relying on the moving `latest` tag.
- The ISO workflow adds a disposable OVMF/QEMU boot-attempt capture. A running QEMU process is deliberately not described as proof of a usable desktop; its logs and monitor status are retained for inspection.

### Next evidence required

1. Re-run recipe, documentation, OCI/SBOM, and ISO workflows on this revision.
2. Confirm the base-image digest lock matches the upstream `45` tag; if it does not, stop and review the new digest rather than silently updating it.
3. Confirm ISO and OCI artifacts upload successfully and independently check their SHA-256 files.
4. Inspect QEMU evidence and demonstrate the live environment or installer in a disposable VM.
5. Record device, network, storage, display, input, update, and rollback results before considering M0 complete.


### Base-image lock correction from CI

The first digest-lock attempt intentionally stopped both OCI and ISO jobs: Skopeo resolved `ghcr.io/blue-build/base-images/fedora-kinoite:45` to `sha256:eb3ca26dcd28aca03f82d7556fb8cd65560bcd4ea12cb80cee89c6a3cdd3617e`, while the initially recorded digest belonged to a different upstream image reference. The lock now records the observed `45` tag digest. The check also creates the artifacts directory before writing its resolution report, and the report uses real newline separators. No build result is accepted from the rejected run.


## 2026-12-14 — OCI passed; ISO validation passed; QEMU command corrected

### Latest CI evidence

- [OCI build run #49392330394](https://github.com/a1n2a3s6/tinymac-os/actions/runs/49392330394) completed successfully on commit `cfdecff056f68d12a34e49d1db8196924d966081`.
- OCI archive verification and SPDX/CycloneDX SBOM generation passed; artifact upload succeeded. Artifact: `tinymac-os-oci-8f422e9d7513c16d98a835cb5eee093ad6ef82ef`, 4,322,368,424 bytes, SHA-256 `a0f74d343e5cc2618a3167222ee31ae2f76783f58137a08393aaaeced86d125c`. Temporary Actions artifact expires 2026-12-21.
- [ISO run #49392330551](https://github.com/a1n2a3s6/tinymac-os/actions/runs/49392330551) successfully generated the ISO and passed ISO 9660 and explicit BIOS/UEFI El Torito catalog checks.
- Its QEMU step failed before VM launch: the shell command contained doubled backslashes, so QEMU received a literal backslash as an argument. Consequently no ISO artifact was uploaded by this run.
- The QEMU command is now expressed as a Bash argument array to avoid YAML/shell line-continuation escaping. The monitor output is checked for a running VM state, and diagnostic logs are configured for artifact upload.

### Remaining proof

A passing QEMU smoke test demonstrates only that the firmware/VM launch path stays alive with the ISO attached. It does not prove the live desktop is usable. The next acceptance step remains inspecting VM output and demonstrating a live session or installer, followed by device/network/storage/update/rollback tests.


## 2026-12-15 — Guest-display boot evidence gate

### Verified baseline

On commit `bb0abfa01e49ff4bc4e622af9873b95a8d2bf2a1`:

- [Recipe validation #49395475156](https://github.com/a1n2a3s6/tinymac-os/actions/runs/49395475156) passed.
- [OCI validation #49395475076](https://github.com/a1n2a3s6/tinymac-os/actions/runs/49395475076) passed, including OCI archive validation and SBOM generation.
- [ISO validation #49395475206](https://github.com/a1n2a3s6/tinymac-os/actions/runs/49395475206) passed ISO generation, ISO 9660 inspection, BIOS/UEFI El Torito catalog validation, checksum creation, QEMU process smoke check, and artifact upload.
- The QEMU step in that baseline only checked that the VM process and monitor remained running. It did **not** prove that the guest reached Fedora userspace, a live environment, KDE, or an installer.

### Implementation change

The ISO workflow now captures guest display evidence rather than relying on process liveness alone:

- Starts QEMU with OVMF and a VNC framebuffer.
- Captures two display frames at separate points during the boot attempt using the QEMU monitor.
- Checks that each frame exists, has a plausible resolution, and is not a flat/empty image.
- Runs Tesseract OCR and requires at least one recognizable Fedora, GRUB, live-session, installer, or Plasma marker.
- Adds both screenshots, OCR output, serial output, QEMU stderr, and monitor status to the ISO artifact.

The resolution check is range-based rather than tied to one hard-coded QEMU framebuffer size.

### CI execution

- Initial hardened run [#49401217967](https://github.com/a1n2a3s6/tinymac-os/actions/runs/49401217967) was cancelled by the workflow's concurrency policy when the follow-up commit arrived. It is not counted as a test result.
- The current source revision is `0c0e31eb7fa053b619f0754e39e000afb0a31447`.
- The rerun [#49401248372](https://github.com/a1n2a3s6/tinymac-os/actions/runs/49401248372) is the relevant ISO validation run. Its final conclusion and uploaded evidence must be inspected before this gate is marked passed.

### Interpretation boundary

Even if the OCR gate passes, it proves only that the guest framebuffer contains a recognized boot-related marker. It does not prove that KDE is interactive, the installer completes, a system can be installed to disk, or hardware peripherals work. Those remain separate acceptance tests.

### Next actions

1. Inspect the current ISO workflow result and download the artifact.
2. Visually inspect both captured frames and compare them with the OCR transcript.
3. If the guest reaches only firmware or GRUB, diagnose the boot chain before proceeding.
4. If a live session or installer is visible, add a virtual disk and test installation/reboot.
5. Test rpm-ostree update and rollback in a disposable VM before any physical installation.


## 2026-12-15 — Alpha 0.1 candidate profile

### Why this change was necessary

The previous recipe contained only the BlueBuild signing module. That was enough to exercise image composition but did not add a tinymac-owned workstation profile. The generated ISO could not honestly be presented as the first tinymac product image.

### Implementation

- Added a DNF package module using the current BlueBuild DNF5 module:
  - Git, curl, wget, jq
  - Fastfetch, btop, Vim
  - Python 3 + pip
  - Node.js + npm
  - GCC/G++, Make, CMake
  - ripgrep and fd-find
- Added a build-time script that writes `/usr/share/tinymac/release` and an experimental notice in `/etc/motd`.
- Kept the upstream Fedora Kinoite 45 KDE Plasma session unchanged. No custom shell, theme, AI service, or custom kernel is claimed.
- Kept image signing as the final recipe module; validation builds continue to use ephemeral keys and do not publish.
- Added the [Alpha 0.1 acceptance plan](ALPHA-0.1.0-ACCEPTANCE.md) with explicit release gates and use warnings.
- Updated project status and README to distinguish the earlier baseline artifacts from candidate Alpha artifacts.
- Updated OCI/ISO workflow triggers to include the base-image lock file.
- Changed OCI concurrency to avoid cancelling an active image build on follow-up commits.
- Corrected OCI/ISO build metadata to record the selected base tag and expected digest rather than a stale `latest` label.

### Reproducibility qualification

The CI resolves `ghcr.io/blue-build/base-images/fedora-kinoite:45` with Skopeo and compares it to the reviewed digest lock. BlueBuild still receives the version tag from the recipe, so this is a tag-drift guard and not yet a proof that the actual build consumed an immutable digest reference. The docs now state that limitation explicitly.

### Candidate CI state

The Alpha recipe commit and subsequent workflow/documentation changes triggered new validation runs. The schema and docs workflows started; OCI and ISO candidates were queued behind earlier expensive jobs. No candidate build is marked passed until the exact current commit has completed the corresponding job and produced inspectable artifacts.

### Next actions

1. Allow the current OCI candidate build and SBOM job to finish; inspect the final conclusion and artifact contents.
2. Allow the current ISO build to finish; inspect the final conclusion and the guest framebuffer images.
3. Fix any package availability or image composition failures before changing the package list further.
4. Prove the ISO reaches the live environment/installer, not merely firmware or GRUB.
5. Add a disposable virtual disk, complete installation, detach the ISO, and boot the installed image.
6. Test the included developer tools and the basic KDE/network/storage/input experience.
7. Test update and rollback in a disposable VM.
8. Only after all Alpha gates pass, create a release candidate and publish a signed image/ISO with checksum, SBOM, provenance, and recovery notes.
