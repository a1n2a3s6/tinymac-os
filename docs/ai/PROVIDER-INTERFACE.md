# AI Provider Interface

**Status:** Architecture proposal.

## Objective

Allow applications to use different model backends without embedding a vendor-specific API into the desktop or system services.

## Proposed interface capabilities

- Provider discovery and explicit selection.
- Model capability metadata.
- Text generation and streaming where supported.
- Structured output where supported.
- Tool/function calling only when explicitly enabled.
- Cancellation and timeout behavior.
- Error normalization without hiding provider-specific details.

## Adapter contract

Each adapter should declare:
- Provider identity and endpoint type.
- Supported capabilities and limitations.
- Authentication method.
- Data sent to the provider.
- Logging and retention behavior known to the client.
- Rate-limit and retry semantics.
- Model identifier and version where available.

## Avoid false portability

Not every provider supports the same context size, tool semantics, multimodal inputs, or structured output. The abstraction must expose capability differences instead of silently pretending all models behave identically.

## Security

Credentials belong in a secret store. They must never appear in URLs, debug logs, crash reports, screenshots, or committed configuration. Provider requests must be user-visible and follow the privacy policy.
