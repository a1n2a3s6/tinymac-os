# tinymac OS 0.1.0-alpha.1 — Acceptance Plan

**Channel:** Experimental alpha  
**Base:** BlueBuild Fedora Kinoite 45  
**Architecture target:** x86_64 first  
**Distribution:** Not published; CI artifacts only  
**Intended use:** Disposable virtual machines and explicitly supported test hardware only

## Release intent

The first alpha is the first project-owned image that adds a defined tinymac package profile and visible project identity to the upstream Fedora Kinoite desktop. It is not a new desktop shell, a macOS clone, a finished AI workstation, or a stable distribution.

The alpha must be useful enough to install in a disposable VM and evaluate, while remaining honest about what is still upstream and what tinymac actually changes.

## Alpha 0.1 scope

### Included in the image

- Fedora Kinoite 45 base and its upstream KDE Plasma session.
- A compact developer command-line baseline:
  - Git, curl, wget, jq
  - Fastfetch, btop, Vim
  - Python 3 and pip
  - Node.js and npm
  - GCC, G++, Make, CMake
  - ripgrep and fd-find
- A tinymac release identity file at `/usr/share/tinymac/release`.
- A short experimental notice in `/etc/motd`.
- BlueBuild signing module during image composition; CI signing keys are ephemeral and artifacts are not published.

### Explicitly not included

- A custom KDE Plasma theme, shell, launcher, dock, settings app, or icon pack.
- A custom kernel, hardware driver bundle, NVIDIA profile, or universal hardware claim.
- AI agent, local model runtime, cloud provider integration, or background AI service.
- Custom installer UI, recovery UI, migration utility, or automatic partitioning policy.
- Automatic update policy beyond whatever the upstream base already provides.
- Public GHCR publication or a stable update channel.

## Acceptance gates

| Gate | Required evidence | Status |
|---|---|---|
| A0 — Recipe | BlueBuild schema validation on the exact candidate commit | Pending |
| A1 — Image | OCI image composition succeeds with the declared developer packages | Pending |
| A2 — Supply chain | OCI archive, SPDX + CycloneDX SBOMs, SHA-256 checks pass and artifacts upload | Pending |
| A3 — ISO | ISO 9660 and BIOS/UEFI boot catalog validate; metadata identifies exact recipe and base digest | Pending |
| A4 — Guest boot | Captured guest frames and logs show the ISO reaches a Fedora live/installer environment; manual visual review required | Not proven |
| A5 — Install | Install into a disposable virtual disk and boot from that disk after detaching the ISO | Not tested |
| A6 — Basic function | KDE session, terminal, network, storage, keyboard and pointer work in the VM | Not tested |
| A7 — Update/recovery | Record deployment before/after update; verify rollback to prior deployment | Not tested |
| A8 — Release hygiene | Known limitations, checksum, SBOM, provenance, recovery instructions, and artifact retention documented | Pending |

A passing schema check is not an image build. An image build is not a boot test. A boot menu is not a live session. A live session is not an installed system. A successful install is not proof of hardware compatibility.

## Candidate release blockers

- Any package unavailable for the selected Fedora 45 repositories.
- Any failure in OCI build, SBOM validation, ISO generation, or BIOS/UEFI catalog inspection.
- No guest evidence beyond firmware or bootloader.
- Failure to install and boot from a virtual disk.
- Missing or broken KDE session, terminal, network, or storage in the VM.
- Update/rollback failure or unclear recovery behavior.
- Missing checksum or mismatched build metadata.

## Build identity requirements

Every candidate artifact must report:

- Source commit SHA.
- Recipe SHA-256.
- Base image name and version tag.
- Expected and observed base-image manifest digest.
- BlueBuild CLI version.
- ISO SHA-256 or OCI archive SHA-256.
- SBOM format and generator version for OCI output.

The current digest check resolves the mutable version tag immediately before composition and fails if it differs from the reviewed lock. It is a drift guard; it is not equivalent to the build consuming an immutable digest reference. Do not describe it as cryptographic pinning of the exact build input until the build command itself consumes the digest.

## Candidate use warning

Do not install this alpha on a primary machine or a disk containing valuable data. Use a disposable VM or a spare device with a verified backup. No support or data-loss guarantee is implied.

## Release decision

The alpha tag and public download are allowed only after A0–A8 have an evidence-backed decision. Until then, the project may produce internal CI candidate artifacts but must not label them as a released operating system.
