# Security Policy

## Project status

tinymac OS is currently an early-stage design and documentation project. It is not yet a released operating system, and it does not currently provide a supported production security baseline.

The requirements in this document describe how security reports should be handled as implementation begins.

## Reporting a vulnerability

**Please do not publish exploitable vulnerability details in a public issue.**

Use GitHub's private vulnerability reporting / Security Advisories feature for this repository when available. If private reporting is not enabled, contact the repository owner through GitHub's private communication channels and request a secure disclosure route.

Include, where possible:

- A concise description of the affected component.
- The impact and realistic attack scenario.
- Steps to reproduce or a proof of concept.
- Affected versions, commits, configurations, and hardware.
- Any known mitigations.

Do not include real credentials, personal data, or third-party secrets in a report.

## Response expectations

The project aims to:

1. Acknowledge a report within a reasonable time.
2. Reproduce and assess the issue.
3. Coordinate a fix and disclosure timeline with the reporter.
4. Credit the reporter if they want public credit.
5. Publish an advisory when disclosure is appropriate.

These are project goals, not a guaranteed service-level agreement while the project is maintained by a small team.

## Scope

Potentially relevant areas include:

- Image build definitions and release artifacts.
- Update, rollback, and signature-verification mechanisms.
- Privileged services and system configuration tools.
- AI integrations that can access files, execute commands, or send data externally.
- Default network services and exposed interfaces.
- Dependency and supply-chain configuration.

Third-party upstream vulnerabilities should generally be reported to the relevant upstream project as well.

## Supported versions

There are no released versions at this time. Once releases exist, supported versions and security update windows will be listed here.

## Security is not a certification

A security policy, threat model, or CI workflow does not prove that an operating system is secure. Security claims will be tied to implemented controls, test evidence, and documented limitations.
