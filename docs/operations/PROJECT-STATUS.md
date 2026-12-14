# Project Status

**Last updated:** 2026-12-15  
**Stage:** M0 — image composition and ISO generation have passed in CI; guest-display boot proof is under validation.  
**Release status:** No public release, supported installer, or hardware-validated OS is available. CI artifacts are engineering evidence only.

## Current implementation

- Draft implementation: [PR #2](https://github.com/a1n2a3s6/tinymac-os/pull/2)
- Branch: `m0/first-image-foundation`
- Recipe: `recipes/recipe.yml`
- Base-image lock: `config/base-image.lock`
- OCI pipeline: `.github/workflows/oci-build-validation.yml`
- ISO pipeline: `.github/workflows/iso-build-validation.yml`
- Base: BlueBuild Fedora Kinoite 45, with a fail-closed digest check against the reviewed lock.
- ISO toolchain: BlueBuild CLI `v0.9.42`; ISO generation is non-publishing.

## Evidence ledger

| Gate | Current evidence | Status |
|---|---|---|
| Recipe schema | Latest completed recipe validation: [#49395475156](https://github.com/a1n2a3s6/tinymac-os/actions/runs/49395475156) | Passed |
| Documentation CI | [#49395474908](https://github.com/a1n2a3s6/tinymac-os/actions/runs/49395474908) | Passed on prior source revision |
| OCI composition, archive export, SPDX + CycloneDX SBOM | [#49395475076](https://github.com/a1n2a3s6/tinymac-os/actions/runs/49395475076) | Passed |
| ISO generation and ISO 9660 structure | [#49395475206](https://github.com/a1n2a3s6/tinymac-os/actions/runs/49395475206) | Passed |
| BIOS + UEFI El Torito catalog | Same ISO run; validator step passed | Passed |
| ISO checksum and artifact upload | Same ISO run; upload step passed | Passed |
| Previous QEMU attempt | Same run; VM process/monitor remained running | Passed as a process smoke test only |
| Guest display / recognizable boot progress | New workflow captures two VNC framebuffer images and OCRs for Fedora/GRUB/live/installer/Plasma markers. [Latest run](https://github.com/a1n2a3s6/tinymac-os/actions) | Pending result |
| Usable live desktop or installer | Requires visual inspection and interactive acceptance | Not proven |
| Installation to virtual disk | No install test | Not tested |
| Network, storage, input, audio, suspend | No device acceptance matrix | Not tested |
| Update and rollback | No before/after deployment test | Not tested |
| Physical hardware | No hardware test | Not tested |
| Public GHCR publication / release signing | No release pipeline or persistent project key | Not implemented |
| Customized Plasma, developer profiles, AI services | Recipe currently contains only the signing module | Not implemented |

## Latest engineering change

The ISO workflow's previous QEMU step proved only that the QEMU process remained alive. It has been replaced with a stronger guest-display probe:

1. Launch the ISO under OVMF/QEMU with a VNC display and serial capture.
2. Capture early and later guest framebuffer images through the QEMU monitor.
3. Verify each image is non-empty, has a plausible framebuffer size, and contains more than a trivial number of colors.
4. Run OCR against both frames and require a recognizable Fedora, GRUB, live-session, installer, or Plasma marker.
5. Upload the screenshots, OCR text, serial log, monitor status, and stderr as evidence.

This is a boot-progress gate, not proof of a usable desktop, successful installation, or broad hardware compatibility. OCR can be imperfect; the captured frames must still be inspected.

## M0 exit criteria

1. Recipe, documentation, OCI, SBOM, and ISO checks pass on the same current revision.
2. ISO structure, BIOS/UEFI catalog, checksum, and artifact are verified.
3. Guest display evidence demonstrates that firmware progressed into a recognizable boot environment.
4. A reviewer visually inspects the screenshots and confirms the live desktop or installer is actually usable.
5. A disposable VM is installed to a virtual disk and rebooted from that disk.
6. Update and rollback are exercised with recorded before/after deployments.
7. Known limitations and reproducible test instructions are published.

## Reporting rule

A successful build is not a boot test. A running VM process is not a usable desktop. OCR detection is not interactive acceptance. An ISO artifact is not an installer release. Only mark each gate complete when its own evidence exists.
