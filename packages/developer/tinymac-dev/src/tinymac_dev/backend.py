"""Safe, user-scoped adapter for Fedora Toolbox."""

from __future__ import annotations

import re
import shutil
import subprocess
from collections.abc import Callable, Sequence

NAME_PATTERN = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_.-]{0,62}$")
IMAGE_PATTERN = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._/:@-]{0,254}$")
Runner = Callable[..., subprocess.CompletedProcess[str]]


class DeveloperEnvironmentError(RuntimeError):
    """An expected, user-actionable environment-management failure."""


def validate_name(name: str) -> str:
    if not NAME_PATTERN.fullmatch(name) or name in {".", ".."}:
        raise DeveloperEnvironmentError(
            "Environment name must be 1-63 characters and contain only "
            "letters, digits, '.', '_' or '-'."
        )
    return name


def validate_image(image: str) -> str:
    if not IMAGE_PATTERN.fullmatch(image) or image.startswith("-") or ".." in image:
        raise DeveloperEnvironmentError("Image reference contains unsupported characters.")
    return image


def require_tool(name: str) -> str:
    path = shutil.which(name)
    if path is None:
        raise DeveloperEnvironmentError(
            f"Required command '{name}' was not found. Install it using your system's "
            "supported package or application mechanism, then retry."
        )
    return path


def run_command(args: Sequence[str], runner: Runner = subprocess.run) -> subprocess.CompletedProcess[str]:
    """Run a fixed-argv command; never invoke a shell or interpolate user input."""
    try:
        result = runner(list(args), text=True, capture_output=True, check=False)
    except OSError as exc:
        raise DeveloperEnvironmentError(f"Could not start {args[0]}: {exc}") from exc
    if result.returncode != 0:
        detail = (result.stderr or result.stdout or "No diagnostic was returned.").strip()
        raise DeveloperEnvironmentError(f"{args[0]} exited with status {result.returncode}: {detail}")
    return result


def create_environment(name: str, image: str | None = None, runner: Runner = subprocess.run) -> str:
    validate_name(name)
    require_tool("toolbox")
    require_tool("podman")
    args = ["toolbox", "create", "--container", name]
    if image:
        args.extend(["--image", validate_image(image)])
    result = run_command(args, runner)
    return result.stdout.strip() or f"Created Toolbox environment '{name}'."


def list_environments(runner: Runner = subprocess.run) -> str:
    require_tool("toolbox")
    require_tool("podman")
    result = run_command(["toolbox", "list", "--containers"], runner)
    return result.stdout.strip() or "No Toolbox environments were reported."


def environment_status(name: str, runner: Runner = subprocess.run) -> str:
    validate_name(name)
    require_tool("podman")
    result = run_command(["podman", "inspect", "--format", "{{.State.Status}}", name], runner)
    status = result.stdout.strip()
    return status or "unknown"


def remove_environment(name: str, runner: Runner = subprocess.run) -> str:
    validate_name(name)
    require_tool("toolbox")
    require_tool("podman")
    result = run_command(["toolbox", "rm", "--force", name], runner)
    return result.stdout.strip() or f"Removed Toolbox environment '{name}'."


def doctor() -> list[tuple[str, bool, str]]:
    checks: list[tuple[str, bool, str]] = []
    for command in ("toolbox", "podman"):
        path = shutil.which(command)
        checks.append((command, path is not None, path or "not found"))
    return checks
