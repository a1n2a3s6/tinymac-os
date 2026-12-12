# Contributing to tinymac OS

Thank you for considering a contribution. tinymac OS is an early-stage project, and careful design review is especially valuable before implementation choices become difficult to change.

## Before you start

1. Read the [README](README.md), [Architecture](docs/ARCHITECTURE.md), and [Roadmap](ROADMAP.md).
2. Search existing issues and discussions to avoid duplicating work.
3. For a large feature, architectural change, dependency, or user-facing behavior, open an issue or discussion before writing substantial code.
4. Be clear about what is implemented, what is proposed, and what still needs testing.

## Ways to contribute

- Architecture reviews and technical research.
- Documentation, diagrams, and examples.
- Reproducible build and test infrastructure.
- Hardware compatibility reports.
- Security reviews and threat-model improvements.
- Developer tooling and AI integration prototypes.
- Bug reports and carefully scoped feature proposals.

## Development workflow

1. Fork the repository.
2. Create a focused branch from `main`.
3. Make the smallest coherent change.
4. Run the checks relevant to your change.
5. Update documentation and examples when behavior changes.
6. Open a pull request using the template.

Suggested branch names:

- `docs/<short-description>`
- `feat/<short-description>`
- `fix/<short-description>`
- `research/<short-description>`

## Pull request expectations

A good pull request should explain:

- **Problem:** What user or engineering problem does this solve?
- **Approach:** What changed and why?
- **Scope:** Which components and files are affected?
- **Validation:** What commands, tests, hardware, or environments were used?
- **Risks:** What could break, and how can it be rolled back?
- **Documentation:** What documentation was updated?

Do not claim tests passed unless they were actually run. Include logs or reproducible steps for non-obvious validation.

## Engineering standards

- Prefer explicit, readable designs over clever abstractions.
- Keep the base operating system small and explain every always-on service.
- Avoid adding a dependency without documenting its purpose, license, maintenance health, and security implications.
- Do not hard-code a single AI provider into shared interfaces.
- Never give an AI agent unrestricted root access as a default.
- Make network access and data transfer visible to users.
- Avoid telemetry by default; any future telemetry must be documented and opt-in.
- Keep user data separate from system state.
- Prefer reproducible and declarative configuration.
- Document hardware-specific assumptions.
- Never commit secrets, access tokens, private keys, personal data, or proprietary model files.

## Commit messages

Use concise, imperative commit messages. A lightweight convention is encouraged:

- `docs: clarify image build stages`
- `feat(ai): add provider capability model`
- `fix(desktop): handle missing display capability`
- `test(system): add rollback smoke test`

## Licensing and contributions

By submitting a contribution, you agree that it is submitted under the repository's Apache License 2.0, unless you and the project owner have explicitly agreed otherwise in writing. You retain ownership of your original contribution. Do not submit material that you do not have the right to license.

Third-party code must be identified with its source, version, license, and any required notices. Do not copy assets or code from websites merely because they are publicly accessible.

## Design discussions

Architecture decisions should be recorded in `docs/DECISIONS/` when they affect platform foundations, security boundaries, update behavior, data handling, or long-term compatibility.

A decision record should state context, decision, alternatives, consequences, and validation criteria. Reversing a decision is allowed; silently changing it is not.

## Code of Conduct

Participation is subject to the [Code of Conduct](CODE_OF_CONDUCT.md). By participating, you agree to follow it.

## Questions

Use [GitHub Discussions](https://github.com/a1n2a3s6/tinymac-os/discussions) for design questions and [GitHub Issues](https://github.com/a1n2a3s6/tinymac-os/issues) for actionable bugs and proposals.
