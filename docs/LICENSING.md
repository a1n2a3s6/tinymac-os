# Licensing and Third-Party Notices

## 1. License for original repository materials

Unless a file or directory states otherwise, original materials in this repository are licensed under the Apache License, Version 2.0. See the root [LICENSE](../LICENSE) file.

SPDX identifier: `Apache-2.0`

Apache-2.0 is a permissive license. Among other things, it provides copyright and patent license grants subject to its terms, requires preservation of specified notices when redistributing, and includes warranty and liability disclaimers.

It is not a custom license and has not been modified by this project.

## 2. Scope

The repository license applies only to material that the project has the right to license. It does not automatically apply to:
- Linux kernel code or upstream distribution packages.
- Fedora, KDE Plasma, Qt, BlueBuild, or other upstream projects.
- Third-party applications, libraries, fonts, icons, themes, and artwork.
- AI model weights, datasets, or model-generated assets with separate terms.
- Hosted AI services and their APIs.
- Trademarks, product names, and logos owned by third parties.

Each component retains its own license and usage conditions.

## 3. Documentation and visual assets

The current repository uses Apache-2.0 as the default license for original repository content. If a separate documentation or asset license is introduced later, the relevant directories and files must carry explicit notices and the README must explain the scope.

Do not assume that an image found online is available for redistribution. New visual assets should be original or have a documented license and attribution.

## 4. Third-party inventory

Before distributing an image, maintain an inventory containing:
- Component and version.
- Source and upstream project.
- License identifier and license text location.
- Required copyright and attribution notices.
- Modifications, if any.
- Whether the component is included in the base image or optional profile.

A software bill of materials should be generated for release artifacts when the build pipeline supports it.

## 5. Model licensing

Model weights and datasets are not necessarily open source and may use terms different from software licenses. Any first-party model catalog must display the exact model source, revision, and license information available at download time.

## 6. Trademarks

Project naming does not grant permission to use upstream trademarks or logos. Third-party names may be used descriptively to identify compatibility or dependencies, subject to their applicable trademark policies.

## 7. Legal note

This document is an engineering and project-maintenance guide, not legal advice. If a distribution includes components with incompatible or unclear terms, do not ship it until the issue has been reviewed.
