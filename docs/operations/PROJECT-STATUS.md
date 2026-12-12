# Project Status

**Last updated:** 2026-12-12  
**Stage:** M0 — first image foundation in progress  
**Release status:** No bootable image or installer published.

## Current implementation

The first project-owned image definition and validation workflows are on the draft branch `m0/first-image-foundation`.

- Draft PR: [#2 — M0: add first tinymac OS image recipe](https://github.com/a1n2a3s6/tinymac-os/pull/2)
- Recipe: `recipes/recipe.yml`
- Build-pipeline plan: `docs/engineering/M0-BUILD-PIPELINE.md`
- Recipe schema workflow: `.github/workflows/recipe-validation.yml`
- OCI build validation workflow: `.github/workflows/oci-build-validation.yml`
- Initial base: BlueBuild Fedora Kinoite base image, `latest` channel (currently Fedora 44 upstream)
- Initial image module: signing policy module
- Build host constraint: Windows, 8 GB RAM, integrated graphics; hosted CI is the preferred image-build environment.

## Evidence ledger

| Capability | State | Evidence / next proof |
|---|---|---|
| Declarative image recipe | Added on draft branch | Review and merge after M0 proof |
| Recipe schema CI | **Passed** | [Latest code-validation run #49022053944 (before this status-only update)](https://github.com/a1n2a3s6/tinymac-os/actions/runs/49022053944) |
| Documentation CI | **Passed** | [Latest documentation run #49022054024 (before this status-only update)](https://github.com/a1n2a3s6/tinymac-os/actions/runs/49022054024) |
| OCI build workflow | Added; corrected build **in progress** | [OCI build workflow and latest run](https://github.com/a1n2a3s6/tinymac-os/actions/workflows/oci-build-validation.yml); first attempt failed at GHCR authentication |
| OCI image build | **Not yet verified** | Corrected non-publishing build is being re-run; first attempt failed at base-manifest authorization |
| Registry publication | Not configured / not claimed | Persistent signing key, public key, protected publish workflow, least-privilege permissions |
| Bootable artifact | Not produced | Establish and test a supported image-to-ISO/install-media path |
| VM boot | Not tested | Boot the project-generated artifact in UEFI VM |
| Physical hardware | Not tested | Hardware report after artifact boot |
| Update / rollback | Not tested | Record repeatable update and rollback experiment |
| Desktop customization | Not implemented | Deferred until base image proof |
| Developer profile | Not implemented | Deferred to M1 |
| AI integration | Not implemented | Deferred to M3 |

## What exists

- Public repository, product vision, architecture, security, licensing, and contribution documentation.
- Initial declarative image recipe on a review branch.
- Recipe schema validation workflow.
- Non-publishing OCI build-validation workflow using encrypted, masked, runner-generated signing material; first run failed at upstream registry authentication; corrected retries are running on the current branch head.
- M0 build-pipeline and acceptance-criteria documentation.

## What does not exist yet

- A successfully built tinymac OCI image.
- A published or independently verifiable tinymac image.
- A bootable ISO or installer.
- A customized desktop session.
- An implemented developer profile.
- An AI provider adapter or local inference integration.
- Hardware compatibility evidence or performance benchmark results.
- Published signed release artifacts.

## Current priority

**M0 — Produce and verify the first project-owned image.**

1. Revalidate the updated recipe and documentation.
2. Complete the corrected non-publishing OCI build in GitHub Actions.
3. Configure persistent signing and registry publication safely.
4. Establish a bootable artifact path from the built image.
5. Boot the project artifact in a disposable UEFI VM.
6. Test update and rollback before any physical installation attempt.

## Reporting rule

Update this file when milestones change. Link commits, workflow runs, logs, artifacts, and issues. A recipe is not a successful build; a successful build is not a boot test; a boot test is not a release. Aspirational language is not proof of completion.
