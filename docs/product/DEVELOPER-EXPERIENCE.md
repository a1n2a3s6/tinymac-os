# Developer Experience

**Status:** Target workflow — implementation pending.

## Design goals

A developer environment should be reproducible, composable, and separate from the system foundation.

## Environment layers

1. **Host foundation:** boot, drivers, desktop, security, updates.
2. **User tools:** terminal, editor, source-control clients, SDK managers.
3. **Project environment:** language versions, dependencies, build tools, services.
4. **AI capability:** selected provider or local runtime, scoped to user intent.

## Proposed workflow

- Clone a repository.
- Inspect its documented environment definition.
- Create or enter an isolated environment.
- Install pinned dependencies.
- Run tests and build commands.
- Save environment changes as reviewable project configuration.

## Requirements

- Avoid hidden global toolchain mutations.
- Keep project dependencies out of the immutable base when practical.
- Support common container workflows without assuming one tool is universally best.
- Document storage and cache locations.
- Make GPU access explicit for AI and compute workloads.
- Never inject secrets into image layers or committed project configuration.

## Initial prototype scope

Start with one representative language/toolchain and one sample project. Prove the lifecycle before adding multiple profiles. The project must publish tested commands, exact versions, and expected outputs before describing the workflow as supported.
