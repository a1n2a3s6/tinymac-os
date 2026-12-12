# Platform Component Matrix

**Status:** Candidate inventory; not a shipped bill of materials.

| Component area | Candidate / direction | Selection question |
|---|---|---|
| Base OS | Fedora Atomic family | Lifecycle, hardware, rollback |
| Desktop | KDE Plasma | Accessibility, Wayland support, customization cost |
| Image build | BlueBuild-style declarative pipeline | Reproducibility, maintenance, trust |
| Display | Wayland | Driver and application compatibility |
| Custom UI | Qt / QML selectively | Whether custom UI solves a real workflow |
| Local inference | llama.cpp / Ollama evaluation | Backend coverage and packaging |
| Hosted inference | Provider adapters | Privacy, credentials, capability mapping |
| Development isolation | Containers / project environments | Portability, GPU access, usability |

Every selected component must have an owner, version policy, license review, security update path, and removal strategy. This table is not a promise that the candidates are already integrated.
