# Observability and Diagnostics

**Status:** Requirements.

## Goals
Help users and maintainers understand system state without collecting unnecessary personal data.

## Diagnostic categories
- Boot and deployment state.
- Hardware and driver inventory.
- Service health and failure reasons.
- Update and rollback history.
- AI runtime and provider connectivity state.
- Resource pressure and performance signals.

## Privacy rules
- Diagnostics should be user-initiated or clearly disclosed.
- Redact tokens, passwords, private keys, and sensitive paths.
- Do not upload logs by default.
- Explain retention and sharing before export.
- Allow local inspection and deletion where practical.

## Report quality
A useful report identifies software versions, hardware class, steps to reproduce, timestamps with timezone, and relevant error messages. It excludes serial numbers, MAC addresses, credentials, and unrelated user content.
