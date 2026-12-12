# Threat Model

**Status:** Initial threat inventory; update as components are implemented.

## Assets
User files and identity; source code and credentials; system image integrity; AI prompts and model files; build infrastructure and release artifacts.

## Threat sources
Malicious packages and dependencies; project scripts and containers; prompt injection in repositories, pages, documents and logs; compromised model sources; malicious endpoints; accidental destructive automation; compromised CI dependencies.

## Objectives
1. Protect user and developer secrets.
2. Prevent untrusted content from becoming privileged instructions.
3. Make external data movement visible.
4. Preserve system integrity and recovery.
5. Make releases traceable to reviewed source and build inputs.

## Initial risk register
| Risk | Impact | Mitigation direction |
|---|---|---|
| AI agent executes destructive command | Data loss / compromise | Permission tiers, preview, confirmation, rollback |
| API key appears in logs | Account compromise | Secret store and redaction tests |
| Malicious dependency enters image | Supply-chain compromise | Pinning, provenance, SBOM, review |
| Artifact is tampered with | System compromise | Signature verification and provenance |
| Model package executes code | Host compromise | Treat files as untrusted; isolate runtime |

Review before adding privileged services, AI tool execution, automatic updates, model downloads, or release signing.
