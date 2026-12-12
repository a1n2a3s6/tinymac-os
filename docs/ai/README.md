# AI Systems Documentation

AI is a first-class optional capability. It must not be a hidden dependency of the operating system.

- [Provider interface](PROVIDER-INTERFACE.md)
- [Local inference](LOCAL-INFERENCE.md)
- [Model catalog and lifecycle](MODEL-CATALOG.md)
- [AI safety and permissions](AI-SAFETY.md)
- [Privacy and data flow](PRIVACY-AND-DATA-FLOW.md)

## Non-negotiable principles

- User chooses local or hosted execution.
- Data movement is visible.
- Credentials are protected.
- Model licenses are surfaced.
- Resource requirements are realistic.
- AI agents do not receive unrestricted root by default.
- Core OS functionality remains available with AI disabled.

All documents describe intended controls until code and tests demonstrate enforcement.
