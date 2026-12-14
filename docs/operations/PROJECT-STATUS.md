# Project Status

**Last updated:** 2026-12-14  
**Stage:** M0 — OCI archive/SBOM pipeline passed; ISO generation and boot validation are being hardened.  
**Release status:** No installer or public OS release is available. The ISO is a CI validation artifact only and has not yet passed a usable-desktop VM test.

## Current implementation

The first project-owned image definition and validation workflows remain on the draft branch [`m0/first-image-foundation`](https://github.com/a1n2a3s6/tinymac-os/tree/m0/first-image-foundation).

- Draft PR: [#2 — M0: add first tinymac OS image recipe](https://github.com/a1n2a3s6/tinymac-os/pull/2)
- Recipe: `recipes/recipe.yml`
- Base-image lock: `config/base-image.lock`
- OCI validation: `.github/workflows/oci-build-validation.yml`
- ISO validation: `.github/workflows/iso-build-validation.yml`
- Base image: BlueBuild Fedora Kinoite, version tag `45`, guarded by the reviewed digest in `config/base-image.lock` (`sha256:eb3ca26dcd28aca03f82d7556fb8cd65560bcd4ea12cb80cee89c6a3cdd3617e).
- The lock is a fail-closed digest check: a tag moving to a different manifest stops CI until a reviewed lock update is committed. The first lock value was rejected by CI; Skopeo resolved the `45` tag to the digest now recorded in the lock.
- BlueBuild CLI used by the ISO workflow: `v0.9.42`.

## Evidence ledger

| Capability | State | Evidence / next proof |
|---|---|---|
| Declarative image recipe | Implemented on draft branch | Review and merge after M0 acceptance |
| Recipe schema validation | Passed in prior CI | [Run #49370407590](https://github.com/a1n2a3s6/tinymac-os/actions/runs/49370407590) |
| Documentation validation | Passed in prior CI | [Run #49370407420](https://github.com/a1n2a3s6/tinymac-os/actions/runs/49370407420) |
| OCI image composition and archive export | Passed | [Run #49380816256](https://github.com/a1n2a3s6/tinymac-os/actions/runs/49380816256) |
| SPDX + CycloneDX SBOM generation | Passed | Included in [OCI run #49380816256](https://github.com/a1n2a3s6/tinymac-os/actions/runs/49380816256) |
| ISO generation | Passed once | [Run #49380816182](https://github.com/a1n2a3s6/tinymac-os/actions/runs/49380816182); ISO created, about 5.2 GB |
| ISO boot-catalog validation | Previous validator false-negative | The log contains both BIOS and UEFI El Torito entries; the old grep expected the wrong output format. Corrected validator is in the current branch revision and awaits CI rerun. |
| ISO artifact upload | Not yet verified | Previous run skipped upload after the false-negative; next run must publish ISO, checksum, and metadata as a short-retention Actions artifact. |
| QEMU UEFI boot attempt | First attempt failed; command quoting fixed and rerun pending | The first run stopped because doubled shell continuation characters were passed as a literal argument. The ISO and boot-catalog checks had already passed. |
| Usable live desktop / installer | Not verified | Requires inspection of boot evidence and successful interaction in the VM. |
| Registry publication | Not configured | No persistent release key, public verification key, or GHCR publish workflow. |
| Physical hardware | Not tested | Deferred until VM boot is proven. |
| Update / rollback | Not tested | Required before any installation or release claim. |
| Desktop customization / developer profile / AI integration | Not implemented | Deferred beyond M0. |

## Artifact and integrity notes

- The successful OCI workflow generated an OCI archive and both SPDX and CycloneDX SBOMs. Its artifact is a temporary GitHub Actions artifact, not a GHCR release.
- The OCI artifact's ZIP checksum identifies the downloaded Actions artifact; it is not interchangeable with the OCI manifest digest or the checksum of the archive inside it.
- The first ISO build produced an ISO 9660 image with an El Torito catalog containing BIOS and UEFI entries. The workflow failed only because its validator parsed the xorriso table incorrectly; the ISO was not uploaded by that run.
- The base-image digest lock makes upstream tag drift visible and fail-closed. It does not make the whole build bit-for-bit reproducible: package repositories, modules, build tools, and timestamps may still vary.

## What exists

- Public project repository and extensive architecture, security, product, and operations documentation.
- Declarative BlueBuild image recipe.
- Recipe-schema and documentation CI.
- Non-publishing OCI archive build with checksum verification and SPDX/CycloneDX SBOMs.
- ISO generation workflow with BIOS/UEFI catalog validation and a disposable UEFI QEMU smoke-capture step.
- Reviewed base-image version and digest lock.

## What does not exist yet

- A public GHCR image or stable release.
- A verified installer or usable live desktop.
- A completed VM acceptance test.
- Physical-hardware compatibility evidence.
- Update and rollback test results.
- Customized desktop, developer profiles, or implemented AI integrations.
- Performance benchmarks or claims.

## M0 acceptance gates

1. Recipe schema and documentation checks pass.
2. OCI archive and both SBOM formats pass validation and are uploaded with checksums.
3. ISO is generated, ISO 9660 and both BIOS/UEFI boot entries are verified, and the ISO artifact is uploaded.
4. Disposable UEFI VM evidence is inspected; a usable live session or installer is demonstrated, not merely a running QEMU process.
5. Network, storage, display, keyboard, update, and rollback tests are recorded before any release decision.

## Reporting rule

A recipe is not a successful build. A successful build is not a boot test. A boot attempt is not a usable desktop. A CI artifact is not a release. Update this ledger only when a workflow run, artifact, log, or repeatable test proves the claim.
