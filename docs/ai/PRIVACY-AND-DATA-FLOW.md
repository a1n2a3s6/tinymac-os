# AI Privacy and Data Flow

**Status:** Policy requirements.

## Data-flow categories

| Data | Local path | Hosted path |
|---|---|---|
| Prompt | Processed by selected local runtime | Sent to configured provider |
| Source code | Remains local if all tools are local | May be transmitted if included in request |
| Credentials | Local secret storage | Used for authentication; never logged |
| Model files | Stored locally | Provider controls hosted model infrastructure |
| Telemetry | Disabled unless explicitly justified and disclosed | Must not be silently bundled with inference |

## User-facing disclosure

Before a hosted request, the interface should identify the provider, explain the relevant data being sent, and provide a way to cancel. Provider privacy terms can change and must be linked for users to review.

## Data minimization

- Send only the context needed for the task.
- Exclude secrets and unrelated files.
- Redact credentials from logs and diagnostics.
- Avoid retaining prompts unless the user explicitly enables history.
- Provide clear controls for local history and cached data.

## Verification

Tests should inspect outbound network requests, ensure local mode does not call hosted endpoints, and verify that credentials do not leak into logs or project files.
