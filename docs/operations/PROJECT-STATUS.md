# Project Status

**Last updated:** 2026-12-12  
**Stage:** M0 — first image composition passed; artifact and boot validation in progress  
**Release status:** No bootable image or installer published.

## Current implementation

The first project-owned image definition and validation workflows are on the draft branch `m0/first-image-foundation`.

- Draft PR: [#2 — M0: add first tinymac OS image recipe](https://github.com/a1n2a3s6/tinymac-os/pull/2)
- Recipe: `recipes/recipe.yml`
- Build-pipeline plan: `docs/engineering/M0-BUILD-PIPELINE.md`
- Recipe schema workflow: `.github/workflows/recipe-validation.yml`
- OCI build validation workflow: `.github/workflows/oci-build-validation.yml`
- Initial base: BlueBuild Fedora Kinoite base image, moving `latest` channel; the successful CI build resolved it to digest `sha256:429bac01000220e2e9dd18ac9e48ee008dadb0f4724b91e4c6d7c022b8ae0484`
- Initial image module: signing policy module
- Build host constraint: Windows, 8 GB RAM, integrated graphics; hosted CI is the preferred image-build environment.

## Evidence ledger

| Capability | State | Evidence / next proof |
|---|---|---|
| Declarative image recipe | Added on draft branch | Review and merge after M0 proof |
| Recipe schema CI | **Passed** | [Run #49022703591](https://github.com/a1n2a3s6/tinymac-os/actions/runs/49022703591) |
| Documentation CI | **Passed** | [Run #49022703606](https://github.com/a1n2a3s6/tinymac-os/actions/runs/49022703606) |
| OCI build workflow | **Passed** with non-publishing composition | [Successful run #49022264696](https://github.com/a1n2a3s6/tinymac-os/actions/runs/49022264696); build stayed in runner cache only |
| OCI image build | **Composition passed; durable artifact pending** | [Archive export run #49022703585](https://github.com/a1n2a3s6/tinymac-os/actions/runs/49022703585) is adding archive verification and artifact upload |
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
- Non-publishing OCI build-validation workflow using encrypted, masked, runner-generated signing material; first complete image composition passed, but Buildx retained the result only in runner cache. An OCI archive export and verification run is now in progress.
- M0 build-pipeline and acceptance-criteria documentation.

## What does not exist yet

- A durable, downloadable or published tinymac OCI image artifact; CI composition has passed, but the result was not exported from BuildKit.
- A published or independently verifiable tinymac image.
- A bootable ISO or installer.
- A customized desktop session.
- An implemented developer profile.
- An AI provider adapter or local inference integration.
- Hardware compatibility evidence or performance benchmark results.
- Published signed release artifacts.

## Current priority

**M0 — Produce and verify the first project-owned image.**

1. Complete the non-publishing OCI archive export and verify its manifest digest and checksum.
2. Generate and inspect an SBOM for the exported image.
3. Configure persistent signing and protected registry publication only after artifact validation.
4. Establish a bootable ISO path from the verified image.
5. Boot the project artifact in a disposable UEFI VM.
6. Test update and rollback before any physical installation attempt.

## Reporting rule

Update this file when milestones change. Link commits, workflow runs, logs, artifacts, and issues. A recipe is not a successful build; a successful build is not a boot test; a boot test is not a release. Aspirational language is not proof of completion.
