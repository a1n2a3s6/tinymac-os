# User Personas and Use Cases

**Status:** Working hypotheses. Validate through interviews and real usage before treating them as research findings.

## Persona A — The software builder
Builds web, desktop, backend, or systems software. Needs stable toolchains, containers, source control, debuggers, and predictable project environments.

**Needs:** reproducibility, fast feedback, low-friction setup, clear system updates.

## Persona B — The AI-native developer
Uses coding agents, model APIs, local inference, embeddings, and automation as part of daily development.

**Needs:** provider choice, credential safety, local/hosted execution clarity, hardware-aware guidance, inspectable actions.

## Persona C — The local-AI experimenter
Tests quantized models, inference engines, accelerators, and model-serving stacks.

**Needs:** runtime compatibility, driver information, model metadata, performance methodology, resource visibility.

## Persona D — The Linux power user
Values transparency, keyboard workflows, composability, and the ability to understand and change the system.

**Needs:** documented configuration, predictable updates, sensible defaults, escape hatches.

## Core use cases

| Use case | User outcome | Validation evidence |
|---|---|---|
| Start a new project | A documented environment is available quickly | Sample project setup test |
| Recreate a workstation | A second machine can reproduce the toolchain | Rebuild/reproducibility test |
| Use hosted AI | User understands which provider receives data | UI and network-flow test |
| Use local AI | Selected model runs within hardware constraints | Runtime profile and measured resource use |
| Update the OS | User can identify the new deployment | Update and rollback test |
| Diagnose a failure | Logs and state are understandable | Reproducible troubleshooting procedure |

## Research questions

- Which developer workflows should be first-class in the initial profile?
- Which hardware combinations are important to validate first?
- What is the smallest useful AI capability that solves a real problem?
- Which settings should be visible in the desktop versus configuration files?
- What level of isolation is practical without making workflows frustrating?

Do not invent survey results or imply that these personas represent a statistically validated market study.
