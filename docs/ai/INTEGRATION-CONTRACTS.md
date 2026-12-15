# AI integration contracts — future boundary

**Status:** interface design only. No AI provider, conversation store, tool executor, or permission broker is implemented by this change.

## Service boundary

A future user-session service may expose provider and model metadata over a versioned D-Bus API. It must run as the logged-in user, have no ambient administrative privileges, and remain optional to login and desktop operation. Provider adapters should be out-of-process and independently restartable.

## Contract concepts

- **Provider descriptor:** stable provider ID, display name, protocol version, capabilities, endpoint class, and credential reference identifier. Never include a credential value.
- **Model descriptor:** provider ID, model ID, display name, modalities/capabilities, context metadata when known, license/source metadata, and local resource estimates when available.
- **Conversation record:** user-owned data with explicit retention and export behavior; no silent cloud synchronization.
- **Context provider:** declared data type, scope, and user-visible access request; no ambient filesystem crawl.
- **Tool registration:** stable tool ID, input schema, declared effects, and required capabilities. Registration does not grant execution permission.
- **Permission request:** exact operation, target resources, reason, expiry, and user decision. High-impact actions require a separate authorization mechanism.
- **Audit event:** timestamp, actor, action ID, decision, and outcome; redact secrets and prompt contents by default.

## Security invariants

1. Model output and retrieved content are untrusted input.
2. No model-generated string is executed as a shell command.
3. No provider credential is returned to the UI, tool process, or logs.
4. No AI component receives root or unrestricted host filesystem access.
5. Every tool has a narrow allowlisted schema and declared effects.
6. Permission decisions are enforced by OS controls, not prompt wording.
7. Cloud transfer is disclosed and explicitly selected by the user.

## Deferred implementation gates

Before an executable agent exists, define a threat model, credential-store backend, D-Bus policy, per-tool sandbox profile, audit retention policy, and adversarial tests. A schema or interface document is not an enforcement mechanism.
