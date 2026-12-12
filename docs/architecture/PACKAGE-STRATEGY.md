# Package and Capability Strategy

**Status:** Design policy.

## Package classes

| Class | Examples | Placement principle |
|---|---|---|
| Core | Boot, networking, storage, desktop dependencies | Required for a functional supported system |
| Platform | Update, diagnostics, hardware integration | Included only when needed for platform integrity |
| Developer profile | Git, selected SDKs, container tools | Optional profile, not mandatory for all users |
| AI capability | Provider clients, local runtime, model manager | Optional and separately configurable |
| Project dependency | Frameworks, libraries, build tools | Project-scoped whenever practical |

## Admission checklist

Before adding a package, record:
- User problem it solves.
- Why it belongs in this layer.
- Upstream health and maintenance status.
- License and redistribution obligations.
- Privileges, services, and network access it requires.
- Update cadence and vulnerability response.
- Removal and rollback behavior.

## Default package philosophy

A package is not free merely because it is open source. It adds update work, attack surface, storage, compatibility obligations, and support burden. Prefer a small set of well-justified defaults.
