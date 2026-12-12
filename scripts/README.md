# Repository Scripts

Scripts in this directory support maintainers and contributors.

## Current script
- `validate_docs.py` checks local Markdown link targets and parses repository SVG assets.

## Script requirements
- Prefer the Python standard library unless a dependency is justified.
- Fail clearly and return a non-zero status on validation errors.
- Do not silently modify repository content.
- Do not read or print secrets.
- Document inputs, outputs, and supported platforms.
- Add tests or fixtures when behavior becomes non-trivial.

OS build scripts belong here only after the image toolchain is selected and validated.
