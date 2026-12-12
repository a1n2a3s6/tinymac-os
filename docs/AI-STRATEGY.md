# AI Strategy

> Status: design requirements. No AI runtime or provider adapter is shipped by this repository yet.

## 1. Product position

AI is a first-class capability of tinymac OS, but the operating system must remain fully usable without AI.

The project is not intended to be tied to one model vendor, hosted API, model family, or local runtime.

## 2. Provider-neutral architecture

Applications should depend on a small internal provider interface rather than directly embedding vendor-specific API behavior.

```mermaid
flowchart TB
    CLIENT["AI-enabled application"]
    API["tinymac provider interface"]
    ROUTER["User-selected provider"]
    HOSTED["Hosted API adapter"]
    LOCAL["Local runtime adapter"]
    META["Model metadata and capability checks"]
    POLICY["Privacy and permission policy"]

    CLIENT --> API --> ROUTER
    ROUTER --> HOSTED
    ROUTER --> LOCAL
    META --> ROUTER
    POLICY --> API
```

The interface should normalize only common capabilities. Provider-specific features must remain discoverable rather than being hidden behind a lowest-common-denominator abstraction.

## 3. Hosted inference

Hosted inference can make powerful models available without requiring equivalent local hardware.

Requirements:
- The user explicitly selects and configures the provider.
- The interface clearly indicates when requests leave the device.
- Credentials are stored using a secure secret mechanism.
- Logs must not expose API keys or sensitive prompt content.
- Provider retention, training, and data-processing terms are outside the operating system's control and must be linked for the user to review.
- Network failures and rate limits must be handled without destabilizing the desktop.

The operating system must not claim that a provider is private or does not train on user data unless that claim is grounded in the provider's current terms.

## 4. Local inference

Local inference can keep model inputs on-device and support offline workflows, but it is constrained by hardware.

The project will evaluate runtimes such as llama.cpp and Ollama. Selection will consider:
- CPU and GPU backend coverage.
- Quantization formats.
- Memory use and context-length behavior.
- Driver and accelerator compatibility.
- Model lifecycle and storage behavior.
- Packaging and update maintenance.
- Runtime license and transitive dependencies.

## 5. Hardware-aware model guidance

A recommendation engine should consider:
- Available system RAM and GPU memory.
- Model parameter count and quantization.
- Context length and KV-cache requirements.
- Runtime overhead.
- Concurrent applications.
- CPU/GPU architecture and driver support.
- Power and thermal limits.

Recommendations must include uncertainty and should be conservative. A model's advertised file size is not the same as its total runtime memory requirement.

## 6. Model provenance and licensing

For every model offered through a first-party catalog, record when available:
- Model name and publisher.
- Exact revision or digest.
- Source URL.
- Model license and link to its terms.
- File size and format.
- Hardware notes.
- Whether the model is downloaded from an upstream source.

A model's license is not replaced by Apache-2.0. Some model licenses impose restrictions that differ from open-source software licenses.

## 7. Agent safety

An AI assistant that can inspect projects or run commands creates a meaningful security risk.

Minimum design requirements:
- Read-only project access by default.
- Explicit user approval before writes outside a scoped workspace.
- No unrestricted root shell.
- Commands shown to the user before execution.
- Separate permissions for filesystem, network, process execution, and system configuration.
- Audit-friendly action history.
- Time-bounded credentials and narrow scopes where possible.
- A safe cancellation mechanism.
- Clear distinction between suggested commands and executed commands.

Prompt injection from source files, documentation, webpages, terminal output, and model responses must be treated as untrusted input. Text found in a project must never be allowed to silently override system policy.

## 8. Privacy principles

- No prompt or source-code upload without an explicit user-selected cloud path.
- No hidden telemetry.
- No background model download without user consent.
- No automatic indexing of home directories.
- Clear retention and cache controls.
- Explain which data is sent to a provider before the first request.
- Provide a way to disable AI integration entirely.

## 9. Failure behavior

If an AI provider is unavailable, the desktop and developer environment must continue working. AI failure must be isolated from core system services.

## 10. Prototype acceptance criteria

An initial AI prototype is acceptable only when:
- A user can identify the selected provider.
- Cloud requests are visibly distinguishable from local inference.
- Credentials are not stored in plaintext configuration or logs.
- Local mode can be tested without network access.
- The application can be disabled without breaking system startup.
- The model's source and license are visible.
- No agent has unrestricted root access.
