# Project Status

**Last updated:** 2026-12-15  
**Stage:** First tinymac-owned image profile is being built and validated for Alpha 0.1.  
**Release status:** No released ISO, public image, or hardware-validated OS exists. CI artifacts are candidates for engineering tests only.

## Current implementation

- Draft implementation: [PR #2](https://github.com/a1n2a3s6/tinymac-os/pull/2)
- Branch: `m0/first-image-foundation`
- Candidate recipe: `recipes/recipe.yml`
- Base-image drift guard: `config/base-image.lock`
- OCI pipeline: `.github/workflows/oci-build-validation.yml`
- ISO pipeline: `.github/workflows/iso-build-validation.yml`
- Base: BlueBuild Fedora Kinoite 45.
- Desktop: upstream KDE Plasma defaults; no custom shell or theme yet.
- Image profile: Git, CLI utilities, Python, Node.js, native build toolchain, and a tinymac release identity file.
- AI runtime and provider integrations: not implemented.
- Image publication: disabled; CI artifacts only.

## Current candidate implementation

The recipe now contains three real image modules:

1. BlueBuild DNF package installation for the initial developer CLI/toolchain profile.
2. A build-time script that adds `/usr/share/tinymac/release` and an experimental notice in `/etc/motd`.
3. BlueBuild signing module, using ephemeral CI signing material.

The image remains Fedora Kinoite with its upstream KDE session. This first alpha is intentionally a thin, reproducible product profile rather than an attempt to replace the desktop before the base has been proven.

## Evidence ledger

| Gate | Latest evidence | Status |
|---|---|---|
| Recipe schema | [Latest validation workflow](https://github.com/a1n2a3s6/tinymac-os/actions) | Pending for Alpha recipe |
| Documentation CI | [Latest documentation workflow](https://github.com/a1n2a3s6/tinymac-os/actions) | Passed on prior candidate; latest run must complete |
| OCI image composition | [Latest OCI workflow](https://github.com/a1n2a3s6/tinymac-os/actions) | Pending for Alpha recipe |
| OCI archive + SPDX/CycloneDX SBOM | Earlier baseline [#49395475076](https://github.com/a1n2a3s6/tinymac-os/actions/runs/49395475076) passed; must rerun on Alpha recipe | Baseline passed; candidate pending |
| ISO generation + ISO 9660 | Earlier baseline [#49395475206](https://github.com/a1n2a3s6/tinymac-os/actions/runs/49395475206) passed; must rerun on Alpha recipe | Baseline passed; candidate pending |
| BIOS + UEFI El Torito catalog | Same earlier ISO run | Baseline passed; candidate pending |
| Guest framebuffer capture + OCR | New workflow; no accepted candidate evidence yet | Pending |
| Usable live desktop / installer | Requires manual visual and interactive acceptance | Not proven |
| Install to virtual disk and reboot | No automated install test | Not tested |
| Network, storage, input, audio, suspend | No device acceptance matrix | Not tested |
| Update and rollback | No before/after deployment test | Not tested |
| Physical hardware | No hardware test | Not tested |
| Public GHCR publication / release signing | No protected release workflow or persistent project key | Not implemented |
| Custom Plasma experience | No custom shell/theme/settings UI | Not implemented |
| AI layer | No local runtime, provider adapter, agent, or permission UI | Not implemented |

## Base image identity and reproducibility

The workflows resolve the selected Fedora Kinoite version tag using Skopeo and compare it with `config/base-image.lock`. This is a fail-closed tag-drift guard. The current BlueBuild recipe still selects the version tag, so the check does not yet prove the build consumed an immutable digest. Build metadata must record both the selected tag and expected digest; do not call this full digest pinning.

## Alpha 0.1 acceptance

The detailed acceptance contract is [Alpha 0.1 Acceptance Plan](ALPHA-0.1.0-ACCEPTANCE.md). The required sequence is:

1. Schema validation on the exact candidate commit.
2. OCI composition with the declared package set.
3. OCI archive, SBOM, and checksum validation.
4. ISO generation and BIOS/UEFI catalog validation.
5. Guest boot evidence beyond firmware/bootloader.
6. Install to a disposable virtual disk and boot without the ISO.
7. Basic KDE, terminal, network, storage, keyboard, and pointer acceptance.
8. Update and rollback verification.
9. Release notes, checksum, SBOM, build identity, and recovery instructions.

## Reporting rule

A successful build is not a boot test. A running VM process is not a usable desktop. OCR detection is not interactive acceptance. An ISO artifact is not an installed OS. A digest comparison against a mutable tag is not the same as building from an immutable digest. Mark each gate complete only when its own evidence exists.
