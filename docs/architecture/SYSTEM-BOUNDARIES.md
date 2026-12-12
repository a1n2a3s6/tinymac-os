# System Boundaries and Responsibility Map

**Status:** Conceptual architecture.

## Responsibility boundaries

| Boundary | Owns | Must not own |
|---|---|---|
| Base OS | Boot, kernel, drivers, core services, updates | Application-specific project dependencies |
| Desktop | Session, settings, navigation, user feedback | Provider credentials or privileged policy decisions |
| Developer environment | Toolchains, project dependencies, build processes | Host-wide system mutation by default |
| AI adapter | Provider protocol, request/response normalization | Hidden data collection or silent provider selection |
| Permission broker (future) | Policy evaluation and scoped authorization | Autonomous unrestricted root access |
| Model manager (future) | Model metadata, storage, lifecycle | Assuming model licenses are interchangeable |

## Data classes

- Public metadata: component names, versions, public model descriptions.
- User content: source code, prompts, documents, local model inputs.
- Credentials: API keys, tokens, SSH keys, certificates.
- System state: configuration, logs, deployment identifiers.
- Security-sensitive operations: privilege escalation, package/image changes, disk operations.

Each class requires an explicit storage, access, and disclosure policy.

## Failure isolation

A model runtime crash must not crash the desktop. A hosted provider outage must not disable local tools. A project container failure must not corrupt the host deployment. An update failure must leave a documented recovery path.

These are requirements to validate through fault injection and integration tests.
