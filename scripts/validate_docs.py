#!/usr/bin/env python3
"""Small dependency-free checks for repository-owned SVG assets and local Markdown links."""
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
errors = []

for svg in (ROOT / "assets").rglob("*.svg"):
    try:
        ET.parse(svg)
    except ET.ParseError as exc:
        errors.append(f"{svg.relative_to(ROOT)}: invalid SVG/XML: {exc}")

for md in ROOT.rglob("*.md"):
    if any(part in {".git", ".venv", "node_modules"} for part in md.parts):
        continue
    content = md.read_text(encoding="utf-8")
    for target in re.findall(r"!?(?:\[[^\]]*\])\(([^)]+)\)", content):
        target = target.strip().split()[0].strip("<>")
        if not target or target.startswith(("http://", "https://", "mailto:", "#", "data:")):
            continue
        target = target.split("#", 1)[0]
        if not target:
            continue
        candidate = (md.parent / target).resolve()
        if not candidate.exists():
            errors.append(f"{md.relative_to(ROOT)}: missing local link target: {target}")

if errors:
    print("\n".join(f"ERROR: {item}" for item in errors))
    sys.exit(1)

print("Documentation checks passed.")
